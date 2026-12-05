"""Fake services for plugin tests. Everything runs in memory."""

from .manifest import find_root, load_manifest
from .runtime import Runtime


class FakeLogs:
    def __init__(self, entries=()):
        self.entries = list(entries)

    def read(self, service, level=None):
        return [
            entry
            for entry in self.entries
            if entry["service"] == service and (level is None or entry["level"] == level)
        ]


class FakeMetrics:
    def __init__(self, series=None):
        self.series = {name: list(points) for name, points in (series or {}).items()}

    def read(self, name):
        return list(self.series.get(name, []))


class FakeTickets:
    def __init__(self, tickets=()):
        self.tickets = list(tickets)

    def read(self, status=None):
        return [t for t in self.tickets if status is None or t["status"] == status]

    def create(self, title, body=""):
        ticket = {"id": f"T-{len(self.tickets) + 1}", "title": title, "body": body, "status": "open"}
        self.tickets.append(ticket)
        return ticket


class FakeNotify:
    def __init__(self):
        self.sent = []

    def send(self, channel, message):
        self.sent.append({"channel": channel, "message": message})


class LocalRuntime(Runtime):
    """Run the plugin in the current folder against fake services.

    Pass starting data for the fakes. After a call, look at the fakes to see what the
    plugin did, for example `runtime.notify.sent`.
    """

    def __init__(self, root=None, *, logs=(), metrics=None, tickets=()):
        self.logs = FakeLogs(logs)
        self.metrics = FakeMetrics(metrics)
        self.tickets = FakeTickets(tickets)
        self.notify = FakeNotify()
        backends = {
            "logs": self.logs,
            "metrics": self.metrics,
            "tickets": self.tickets,
            "notify": self.notify,
        }
        super().__init__(load_manifest(find_root(root)), backends)
