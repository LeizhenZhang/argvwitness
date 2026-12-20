# API and CLI reference

The import package is `argvwitness`. The following interfaces are taken from the current source declarations. See the [user guide](guide.md) for input contracts, outcome semantics and operational limits.

## Package exports

```python
from argvwitness import Comparison, ParseOutcome, Parsed, compare, compare_many
```

## `Comparison`

| Field | Annotation |
|---|---|
| `argv` | `list[str]` |
| `old` | `ParseOutcome` |
| `new` | `ParseOutcome` |
| `changes` | `list[dict]` |
| `location` | `str \| None` |

Public methods and properties: `changed`, `status`, `to_dict`.

[Implementation source](https://github.com/LeizhenZhang/argvwitness/blob/main/src/argvwitness/compare.py)

## `ParseOutcome`

| Field | Annotation |
|---|---|
| `kind` | `str` |
| `values` | `dict` |
| `types` | `dict` |
| `provided` | `set[str] \| None` |
| `reason` | `str \| None` |

Public methods and properties: `accepted`, `to_dict`.

[Implementation source](https://github.com/LeizhenZhang/argvwitness/blob/main/src/argvwitness/compare.py)

## `Parsed`

| Field | Annotation |
|---|---|
| `values` | `dict` |
| `provided` | `set[str] \| None` |

[Implementation source](https://github.com/LeizhenZhang/argvwitness/blob/main/src/argvwitness/compare.py)

## `compare`

```python
compare(old_parser, new_parser, *, argv, location: str | None=None) -> Comparison
```

[Implementation source](https://github.com/LeizhenZhang/argvwitness/blob/main/src/argvwitness/compare.py)

## `compare_many`

```python
compare_many(old_parser, new_parser, invocations) -> list[Comparison]
```

[Implementation source](https://github.com/LeizhenZhang/argvwitness/blob/main/src/argvwitness/compare.py)

## Implementation modules

- [`argvwitness.__init__`](https://github.com/LeizhenZhang/argvwitness/blob/main/src/argvwitness/__init__.py)
- [`argvwitness.compare`](https://github.com/LeizhenZhang/argvwitness/blob/main/src/argvwitness/compare.py)
