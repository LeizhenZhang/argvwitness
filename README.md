# argvwitness

Compare trusted pure command-line parsing against saved token arrays. Report changed defaults, value types and accepted or rejected invocations without dispatching parsed command handlers.

```python
import argparse
from argvwitness import compare

old, new = argparse.ArgumentParser(), argparse.ArgumentParser()
old.add_argument("--limit", type=int, default=100)
new.add_argument("--limit", type=int, default=None)
report = compare(old, new, argv=[], location="example.py:1")
assert report.changed
assert report.changes[0]["old_is_default"]
assert not compare(old, new, argv=["--limit", "100"]).changed
print(report.to_dict())
```

`compare(old_parser, new_parser, *, argv, location=None)` accepts standard argparse parsers or pure functions taking a list of strings and returning a mapping or Namespace. `compare_many` accepts token lists or dictionaries with `argv` and `location`. Argument strings must already be tokenized. Shell syntax is outside this release.

Results expose `old`, `new`, `changes`, `changed`, `status` and `to_dict()`. `status` is CHANGED, UNCHANGED or UNKNOWN. Unsupported custom actions and converters yield UNKNOWN and require an explicit pure adapter. Adapters can return `Parsed(values, provided=...)` to supply explicit-input provenance. Otherwise their default provenance is unknown. Argparse defaults and provided options are traced on a copy of the parser, including child parsers. The original parser is unchanged.

Help text alone is excluded from behavioral comparisons. Callable defaults are identified by qualified name and never invoked. This checks parsing results and binding identities; command execution is outside the comparison. Supplied parsers and adapters must be trusted and pure. Output capture during parsing is intended for serial use.

## Local development

```sh
python -m pip install -e '.[dev]'
python -m pytest -q
python -m build
python -m twine check dist/*
```

Install the generated wheel in a clean environment and run `examples/defaults.py`. The local validation report lists actual results. Licensed under the MIT License. See [LICENSE](LICENSE). PyPI publication is pending.

Source: https://github.com/LeizhenZhang/argvwitness
