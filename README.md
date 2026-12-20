# argvwitness

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/LeizhenZhang/argvwitness/main/docs/assets/banner-mobile.svg">
  <img src="https://raw.githubusercontent.com/LeizhenZhang/argvwitness/main/docs/assets/banner.svg" alt="argvwitness: Find command meanings that changed.">
</picture>

[![Documentation Status](https://github.com/LeizhenZhang/argvwitness/actions/workflows/docs.yml/badge.svg)](https://leizhenzhang.github.io/argvwitness/) [![Tests](https://github.com/LeizhenZhang/argvwitness/actions/workflows/test.yml/badge.svg)](https://github.com/LeizhenZhang/argvwitness/actions/workflows/test.yml) [![PyPI version](https://img.shields.io/pypi/v/argvwitness?color=475569)](https://pypi.org/project/argvwitness/) [![Python requirement](https://img.shields.io/badge/Python-%3E%3D3.10-3776AB?logo=python&logoColor=white)](https://github.com/LeizhenZhang/argvwitness/blob/main/pyproject.toml) [![License](https://img.shields.io/github/license/LeizhenZhang/argvwitness)](https://github.com/LeizhenZhang/argvwitness/blob/main/LICENSE)

[![Release History](https://img.shields.io/badge/%E2%9C%8D%EF%B8%8F_Release_History%21--None.svg?style=social&logo=github)](https://github.com/LeizhenZhang/argvwitness/releases) [![GitHub stars](https://img.shields.io/github/stars/LeizhenZhang/argvwitness?style=social)](https://github.com/LeizhenZhang/argvwitness/stargazers)

[Documentation](https://leizhenzhang.github.io/argvwitness/) · [Quick start](#quick-start) · [User guide](https://leizhenzhang.github.io/argvwitness/guide/) · [API reference](https://leizhenzhang.github.io/argvwitness/reference/) · [Examples](https://leizhenzhang.github.io/argvwitness/examples/) · [Release history](https://github.com/LeizhenZhang/argvwitness/releases)

Compare trusted command-line parsers against saved argument arrays.

## What it does

- Compare existing tokenized command lines.
- Distinguish explicit input from parser defaults.
- Inspect pure parsers without dispatching handlers.

## Install

```sh
python -m pip install argvwitness==0.1.0
```

Python >=3.10 is declared by the package metadata. See [validation](https://leizhenzhang.github.io/argvwitness/validation/) for the interpreters and integrations actually tested.

## Quick start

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

## How it works

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/LeizhenZhang/argvwitness/main/docs/assets/workflow-mobile.svg">
  <img src="https://raw.githubusercontent.com/LeizhenZhang/argvwitness/main/docs/assets/workflow.svg" alt="argvwitness workflow">
</picture>

## Documentation

| Start here | What you will find |
|---|---|
| [Getting started](https://leizhenzhang.github.io/argvwitness/getting-started/) | Installation, first run and environment requirements |
| [User guide](https://leizhenzhang.github.io/argvwitness/guide/) | Project-specific behavior, options and supported inputs |
| [API and CLI reference](https://leizhenzhang.github.io/argvwitness/reference/) | Source-derived interfaces and command entry points |
| [Examples](https://leizhenzhang.github.io/argvwitness/examples/) | Runnable examples and configuration recipes |
| [Validation and limits](https://leizhenzhang.github.io/argvwitness/validation/) | Actual checks and compatibility boundaries |
| [Troubleshooting](https://leizhenzhang.github.io/argvwitness/troubleshooting/) | Common failure states and what to inspect |
| [Release history](https://github.com/LeizhenZhang/argvwitness/blob/main/CHANGELOG.md) | Published version history and unreleased changes |

## Release status

Current PyPI release: **0.1.0**. Install from PyPI with the command above.

Documentation follows the current `main` branch. Version-tagged source is available from [GitHub Releases](https://github.com/LeizhenZhang/argvwitness/releases).

## Contributing

See [CONTRIBUTING.md](https://github.com/LeizhenZhang/argvwitness/blob/main/CONTRIBUTING.md) for local checks, documentation builds and issue guidance.

## License

[MIT License](https://github.com/LeizhenZhang/argvwitness/blob/main/LICENSE). Copyright (c) 2026 Leizhen Zhang.
