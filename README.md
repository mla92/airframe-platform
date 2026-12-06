# airframe-platform

Airframe is a fictional platform. Teams build small plugins on it.
This repository is the platform service and its SDK (the Python package `airframe`).

This is a demo project. Nothing here is real.

## What is in this repository

| Path | What it is |
|---|---|
| `src/airframe/` | The SDK: manifest, runtime, test fakes, `airframe` command |
| `tests/` | SDK tests |
| `docs/` | Guides, SDK reference, permissions, migration guide, release notes |
| `.github/` | CI and the pull request template |

## Try it

```
python -m venv .venv
.venv\Scripts\activate
pip install -e . pytest
pytest
airframe version
```

## Release rule

When we ship a change that plugin authors can see, we ship the context in the same commit:
code, docs, release notes, and the migration skill. The pull request template has a
"What applies?" checklist for this.

Start with [docs/getting-started.md](docs/getting-started.md).
