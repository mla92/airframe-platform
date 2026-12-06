# Getting started

An Airframe plugin is a small Python project. It has three parts:

| File | Purpose |
|---|---|
| `airframe.toml` | Plugin name and the SDK version it uses |
| `plugin.py` | Your operations |
| `tests/` | Tests that run against fake services |

## 1. The manifest

```toml
name = "my-plugin"
sdk = "2.0.0"
permissions = ["logs:read"]
```

`sdk` is the SDK version your plugin uses. Keep it in this one file.
To move to a new SDK version, change this line and install that version.

`permissions` lists every permission your plugin uses. See [permissions.md](permissions.md).

## 2. An operation

```python
from airframe import operation

@operation
def count_errors(ctx, service):
    return len(ctx.logs.read(service, level="error"))
```

An operation is a function with the `@operation` decorator.
Its first argument is `ctx`. Use `ctx` to reach platform services such as logs and tickets.

## 3. A test

```python
from airframe.testing import LocalRuntime

def test_count_errors():
    runtime = LocalRuntime(logs=[{"service": "api", "level": "error", "message": "timeout"}])
    assert runtime.call("count_errors", service="api") == 1
```

`LocalRuntime` finds `airframe.toml` in the current folder or a parent folder.
Run the tests from the root of your plugin.

## 4. Check the plugin

```
airframe check
```

See [sdk-reference.md](sdk-reference.md) for all services and commands.
