# SDK reference (v2)

## Services

An operation reaches services through `ctx`. Each call needs a permission.
Declare it in `airframe.toml`. See [permissions.md](permissions.md).

| Call | Permission | What it does |
|---|---|---|
| `ctx.logs.read(service, level=None)` | `logs:read` | Return log entries for a service. Filter by level if you want. |
| `ctx.metrics.read(name)` | `metrics:read` | Return the data points of a metric. |
| `ctx.tickets.read(status=None)` | `tickets:read` | Return tickets. Filter by status if you want. |
| `ctx.tickets.create(title, body="")` | `tickets:write` | Create a ticket and return it. |
| `ctx.notify.send(channel, message)` | `notify:send` | Send a message to a channel. |

A call without its declared permission raises `PermissionDenied`.

## Testing

`airframe.testing.LocalRuntime` runs your plugin against fake services in memory.

```python
runtime = LocalRuntime(
    logs=[...],            # log entries: service, level, message
    metrics={"cpu": [...]},  # metric name to data points
    tickets=[...],         # tickets: id, title, body, status
)
runtime.call("operation_name", argument=value)
runtime.notify.sent        # messages the plugin sent
runtime.tickets.tickets    # all tickets, including new ones
```

## The `airframe` command

| Command | What it does |
|---|---|
| `airframe version` | Print the installed SDK version. |
| `airframe info [path]` | Show the plugin name, SDK versions, and declared permissions. |
| `airframe check [path]` | Check the manifest and the permissions. Exit code 1 if there is a problem. |

`airframe check` confirms that the SDK pinned in `airframe.toml` is the SDK that is installed.
It also reads your plugin code (not the tests) and compares the permissions it uses with the
permissions you declared. It reports `used but not declared` and `declared but not used`.
Both fail the check. See [troubleshooting.md](troubleshooting.md).
