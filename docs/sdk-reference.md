# SDK reference (v1)

## Services

An operation reaches services through `ctx`.

| Call | What it does |
|---|---|
| `ctx.logs.read(service, level=None)` | Return log entries for a service. Filter by level if you want. |
| `ctx.metrics.read(name)` | Return the data points of a metric. |
| `ctx.tickets.read(status=None)` | Return tickets. Filter by status if you want. |
| `ctx.tickets.create(title, body="")` | Create a ticket and return it. |
| `ctx.notify.send(channel, message)` | Send a message to a channel. |

In SDK v1 every plugin can use every service.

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
| `airframe info [path]` | Show the plugin name and SDK versions. |
| `airframe check [path]` | Check the manifest. Exit code 1 if there is a problem. |

`airframe check` in v1 confirms that the SDK pinned in `airframe.toml` is the SDK that is installed.
