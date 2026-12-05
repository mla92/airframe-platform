# Permissions

Since SDK 2.0.0, a plugin must declare every permission it uses.
The runtime denies a permission that is not declared.

## Declare permissions

List them in `airframe.toml`:

```toml
name = "my-plugin"
sdk = "2.0.0"
permissions = ["logs:read", "tickets:write"]
```

Declare only what the plugin uses. Do not add extra permissions "just in case".

## Permission list

| Permission | What it allows |
|---|---|
| `logs:read` | `ctx.logs.read(...)` |
| `metrics:read` | `ctx.metrics.read(...)` |
| `tickets:read` | `ctx.tickets.read(...)` |
| `tickets:write` | `ctx.tickets.create(...)` |
| `notify:send` | `ctx.notify.send(...)` |

## What happens if you forget one

The call fails with `PermissionDenied`. The message names the permission:

```
PermissionDenied: plugin 'my-plugin' used 'logs:read' but did not declare it. Add "logs:read" to permissions in airframe.toml.
```

## Find the permissions your plugin uses

Look at every call of the form `ctx.<service>.<method>(...)` in your plugin code.
This includes helper functions. If a helper receives `ctx` and calls `ctx.notify.send(...)`,
then the plugin needs `notify:send`, even if `plugin.py` never calls it directly.

`airframe check` does this for you. It reads all your plugin code (not the tests) and reports:

- `used but not declared`: the code uses a permission that `airframe.toml` does not list.
- `declared but not used`: `airframe.toml` lists a permission that no code uses.

Both fail the check. See [troubleshooting.md](troubleshooting.md).

`airframe check` finds calls written as `<name>.<service>.<method>(...)`.
It does not follow a service that was first stored in a variable.
