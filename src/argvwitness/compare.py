"""Observe parsing outcomes without dispatching parsed command handlers."""

import argparse
import contextlib
import copy
import io
import math
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Parsed:
    values: dict
    provided: set[str] | None = None


@dataclass
class ParseOutcome:
    kind: str
    values: dict
    types: dict
    provided: set[str] | None
    reason: str | None = None

    @property
    def accepted(self) -> bool:
        return self.kind in {"parsed", "help"}

    def to_dict(self) -> dict:
        value = asdict(self)
        value["provided"] = sorted(self.provided) if self.provided is not None else None
        value["accepted"] = self.accepted
        return value


@dataclass
class Comparison:
    argv: list[str]
    old: ParseOutcome
    new: ParseOutcome
    changes: list[dict]
    location: str | None = None

    @property
    def changed(self) -> bool:
        return bool(self.changes)

    @property
    def status(self) -> str:
        if "unsupported" in {self.old.kind, self.new.kind}:
            return "UNKNOWN"
        return "CHANGED" if self.changed else "UNCHANGED"

    def to_dict(self) -> dict:
        return {
            "argv": self.argv,
            "location": self.location,
            "changed": self.changed,
            "status": self.status,
            "old": self.old.to_dict(),
            "new": self.new.to_dict(),
            "changes": self.changes,
        }


def _clean(value):
    if value is None or isinstance(value, (str, int, bool)):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else {"float": str(value)}
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, (list, tuple)):
        return [_clean(item) for item in value]
    if isinstance(value, dict) and all(isinstance(k, str) for k in value):
        return {k: _clean(v) for k, v in value.items()}
    if callable(value):
        return {"callable": value.__module__ + ":" + value.__qualname__}
    raise TypeError("A pure adapter is required for nonstandard parsed values")


def _tracked_parser(parser, provided):
    parser = copy.deepcopy(parser)
    positional_defaults = {}
    visited = set()
    allowed = {
        argparse._StoreAction,
        argparse._StoreConstAction,
        argparse._StoreTrueAction,
        argparse._StoreFalseAction,
        argparse._AppendAction,
        argparse._AppendConstAction,
        argparse._CountAction,
        argparse._HelpAction,
        argparse._VersionAction,
        argparse._SubParsersAction,
        argparse._ExtendAction,
        argparse.BooleanOptionalAction,
    }

    def wrap(current):
        if id(current) in visited:
            return
        visited.add(id(current))
        for action in current._actions:
            original = type(action)
            if original not in allowed or action.type not in {None, str, int, float, Path}:
                raise TypeError("Custom actions and converters require a pure parsing adapter")
            if isinstance(action, argparse._SubParsersAction):
                for child in action.choices.values():
                    wrap(child)
            if not action.option_strings and action.nargs in {"?", "*"}:
                marker = object()
                positional_defaults[id(marker)] = (marker, action.default, action.type)
                action.default = marker

            class TrackingAction(original):
                def __call__(self, parser, namespace, values, option_string=None):
                    if self.dest != argparse.SUPPRESS and id(values) not in positional_defaults:
                        provided.add(self.dest)
                    return super().__call__(parser, namespace, values, option_string)

            action.__class__ = TrackingAction

    wrap(parser)
    return parser, positional_defaults


def _parse(parser, argv):
    provided = None
    stream = io.StringIO()
    try:
        with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
            if isinstance(parser, argparse.ArgumentParser):
                provided = set()
                tracked, defaults = _tracked_parser(parser, provided)
                values = vars(tracked.parse_args(argv))
                for name, value in list(values.items()):
                    entry = defaults.get(id(value))
                    if entry and entry[0] is value:
                        _, default, converter = entry
                        if default == argparse.SUPPRESS:
                            values.pop(name)
                        else:
                            values[name] = (
                                converter(default)
                                if isinstance(default, str) and converter
                                else default
                            )
            else:
                output = parser(list(argv))
                if isinstance(output, Parsed):
                    values, provided = output.values, output.provided
                else:
                    values = vars(output) if isinstance(output, argparse.Namespace) else output
                if not isinstance(values, dict):
                    raise TypeError("Parsing adapters must return a mapping, Namespace or Parsed")
        return ParseOutcome(
            "parsed", _clean(values), {k: type(v).__qualname__ for k, v in values.items()}, provided
        )
    except SystemExit as exc:
        return ParseOutcome(
            "help" if exc.code in (0, None) else "rejected",
            {},
            {},
            provided,
            stream.getvalue().strip(),
        )
    except TypeError as exc:
        return ParseOutcome("unsupported", {}, {}, provided, str(exc))
    except Exception as exc:  # noqa: BLE001 - keep a pure adapter failure within its batch item
        return ParseOutcome("rejected", {}, {}, provided, f"{type(exc).__name__}: {exc}")


def compare(old_parser, new_parser, *, argv, location: str | None = None) -> Comparison:
    if not isinstance(argv, (list, tuple)) or not all(isinstance(a, str) for a in argv):
        raise ValueError("argv must be a tokenized list of strings")
    old, new = _parse(old_parser, argv), _parse(new_parser, argv)
    changes = []
    if old.kind != new.kind:
        changes.append({"field": "parsing_outcome", "old": old.kind, "new": new.kind})
    if old.kind == new.kind == "parsed":
        import json

        for key in sorted(old.values.keys() | new.values.keys()):
            left = json.dumps([old.types.get(key), old.values.get(key)], sort_keys=True)
            right = json.dumps([new.types.get(key), new.values.get(key)], sort_keys=True)
            if (key in old.values) != (key in new.values) or left != right:
                changes.append(
                    {
                        "field": key,
                        "old_value": old.values.get(key),
                        "new_value": new.values.get(key),
                        "old_type": old.types.get(key),
                        "new_type": new.types.get(key),
                        "old_is_default": key not in old.provided
                        if old.provided is not None
                        else None,
                        "new_is_default": key not in new.provided
                        if new.provided is not None
                        else None,
                    }
                )
    return Comparison(list(argv), old, new, changes, location)


def compare_many(old_parser, new_parser, invocations) -> list[Comparison]:
    return [
        compare(old_parser, new_parser, argv=item["argv"], location=item.get("location"))
        if isinstance(item, dict)
        else compare(old_parser, new_parser, argv=item)
        for item in invocations
    ]
