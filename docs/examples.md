# Examples

## `defaults.py`

[Source](https://github.com/LeizhenZhang/argvwitness/blob/main/examples/defaults.py)

```sh
python examples/defaults.py
```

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
