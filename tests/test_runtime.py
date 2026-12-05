import pytest

from airframe.errors import OperationError, PermissionDenied
from airframe.testing import LocalRuntime

LOG_PLUGIN = """
    from airframe import operation

    @operation
    def count_errors(ctx, service):
        return len(ctx.logs.read(service, level="error"))
"""


def test_operation_runs_against_fakes(make_plugin):
    root = make_plugin(LOG_PLUGIN, permissions=["logs:read"])
    runtime = LocalRuntime(
        root,
        logs=[
            {"service": "api", "level": "error", "message": "timeout"},
            {"service": "api", "level": "info", "message": "ok"},
        ],
    )
    assert runtime.operations() == ["count_errors"]
    assert runtime.call("count_errors", service="api") == 1


def test_unknown_operation(make_plugin):
    runtime = LocalRuntime(make_plugin(LOG_PLUGIN, permissions=["logs:read"]))
    with pytest.raises(OperationError, match="no operation 'nope'"):
        runtime.call("nope")


def test_plugin_can_import_helpers_next_to_it(make_plugin):
    root = make_plugin(
        """
        from airframe import operation
        from helpers_for_test import shout

        @operation
        def hello(ctx):
            return shout("hi")
        """,
        extra_files={"helpers_for_test.py": "def shout(text):\n    return text.upper()\n"},
    )
    assert LocalRuntime(root).call("hello") == "HI"


def test_unknown_service_method(make_plugin):
    root = make_plugin(
        """
        from airframe import operation

        @operation
        def broken(ctx):
            return ctx.logs.delete("api")
        """
    )
    with pytest.raises(AttributeError, match="no method 'delete'"):
        LocalRuntime(root).call("broken")


def test_undeclared_permission_is_denied_and_named(make_plugin):
    runtime = LocalRuntime(make_plugin(LOG_PLUGIN))
    with pytest.raises(PermissionDenied) as error:
        runtime.call("count_errors", service="api")
    assert str(error.value) == (
        "plugin 'demo-plugin' used 'logs:read' but did not declare it. "
        'Add "logs:read" to permissions in airframe.toml.'
    )


def test_denied_call_does_not_reach_the_service(make_plugin):
    root = make_plugin(
        """
        from airframe import operation

        @operation
        def send(ctx):
            ctx.notify.send("ops", "hello")
        """,
        permissions=["logs:read"],
    )
    runtime = LocalRuntime(root)
    with pytest.raises(PermissionDenied, match="notify:send"):
        runtime.call("send")
    assert runtime.notify.sent == []
