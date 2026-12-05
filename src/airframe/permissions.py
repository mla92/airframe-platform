"""The permissions the platform knows about.

Each service method needs one permission. The key is "service.method".
"""

CATALOG = {
    "logs.read": "logs:read",
    "metrics.read": "metrics:read",
    "tickets.read": "tickets:read",
    "tickets.create": "tickets:write",
    "notify.send": "notify:send",
}

SERVICES = tuple(sorted({key.split(".")[0] for key in CATALOG}))

ALL = frozenset(CATALOG.values())
