# Getting started

## Install

```sh
python -m pip install argvwitness==0.1.0
```

Python >=3.10 is declared by the package metadata. See [validation](validation.md) for the interpreters and integrations actually tested.

## Run the first example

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

An executable version is available in `examples/defaults.py`.

## Continue

Read the [user guide](guide.md) for the full behavior contract and the [troubleshooting guide](troubleshooting.md) for incomplete or failed outcomes.
