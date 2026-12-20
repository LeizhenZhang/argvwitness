import argparse

from argvwitness import compare, compare_many


def make(default=100, value_type=int):
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=value_type, default=default)
    return parser


def test_changed_default_and_explicit_value():
    result = compare(make(), make(None), argv=[])
    assert result.changed
    assert result.changes[0]["field"] == "limit"
    assert result.changes[0]["old_is_default"] is True
    assert not compare(make(), make(None), argv=["--limit", "100"]).changed


def test_types_rejections_and_batch_survive_systemexit():
    assert compare(make(), make(value_type=str), argv=["--limit", "100"]).changed
    reports = compare_many(make(), make(value_type=int), [["--unknown"], ["--limit", "5"]])
    assert not reports[0].old.accepted
    assert reports[1].old.accepted
    assert not reports[1].changed
    assert compare(make(), argparse.ArgumentParser(), argv=["--limit", "5"]).changed


def test_boolean_inversion_and_help_only_changes():
    old, new = (
        argparse.ArgumentParser(description="old"),
        argparse.ArgumentParser(description="new"),
    )
    old.add_argument("--cache", action="store_true")
    new.add_argument("--cache", action="store_false")
    assert compare(old, new, argv=[]).changed
    assert not compare(old, new, argv=["--help"]).changed


def test_positionals_subcommands_append_and_no_handler_execution():
    calls = []

    def handler():
        calls.append(True)

    parser = argparse.ArgumentParser()
    child = parser.add_subparsers(dest="command").add_parser("export")
    child.add_argument("--item", action="append", default=[])
    child.add_argument("value", nargs="?", default="default")
    child.set_defaults(func=handler)
    report = compare(
        parser, parser, argv=["export", "--item", "one", "default"], location="script:7"
    )
    assert not report.changed and not calls
    assert report.old.provided >= {"command", "item", "value"}
    assert report.location == "script:7"
    missing = compare(parser, parser, argv=["export"])
    assert "value" not in missing.old.provided
    assert missing.old.values["value"] == "default"


def test_custom_actions_require_explicit_pure_adapter():
    class Custom(argparse.Action):
        def __call__(self, parser, namespace, values, option_string=None):
            raise AssertionError("Custom action must not execute")

    parser = argparse.ArgumentParser()
    parser.add_argument("--value", action=Custom)
    result = compare(parser, parser, argv=["--value", "x"])
    assert result.old.kind == "unsupported"
    assert result.status == "UNKNOWN"


def test_subcommand_defaults_and_aliases_are_independent():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("one", aliases=["first"]).add_argument("value", nargs="?", default="one")
    commands.add_parser("two").add_argument("value", nargs="?", default="two")
    for name, value in [("one", "one"), ("first", "one"), ("two", "two")]:
        result = compare(parser, parser, argv=[name])
        assert result.status == "UNCHANGED"
        assert result.old.values["value"] == value
        assert "value" not in result.old.provided
