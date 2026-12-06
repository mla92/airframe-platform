import pytest

from airframe.errors import AirframeError
from airframe.scan import used_permissions


def test_finds_a_direct_call_with_its_line(make_plugin):
    root = make_plugin(
        """
        from airframe import operation

        @operation
        def run(ctx):
            return ctx.logs.read("api")
        """
    )
    assert used_permissions(root) == {"logs:read": ["plugin.py:6"]}


def test_finds_a_permission_used_only_in_a_helper(make_plugin):
    root = make_plugin(
        """
        from airframe import operation
        from helpers import alert

        @operation
        def run(ctx):
            alert(ctx, "hi")
        """,
        extra_files={"helpers.py": 'def alert(context, text):\n    context.notify.send("ops", text)\n'},
    )
    assert used_permissions(root) == {"notify:send": ["helpers.py:2"]}


def test_write_methods_map_to_their_own_permission(make_plugin):
    root = make_plugin(
        """
        from airframe import operation

        @operation
        def run(ctx):
            ctx.tickets.read()
            ctx.tickets.create("title")
        """
    )
    assert set(used_permissions(root)) == {"tickets:read", "tickets:write"}


def test_ignores_tests_tools_and_other_calls(make_plugin, tmp_path):
    root = make_plugin("value = settings.logs.read\nother = thing.logs.tail('x')\n")
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_x.py").write_text("def t(ctx):\n    ctx.logs.read('a')\n", encoding="utf-8")
    (tmp_path / "tools").mkdir()
    (tmp_path / "tools" / "x.py").write_text("def t(ctx):\n    ctx.notify.send('a', 'b')\n", encoding="utf-8")
    assert used_permissions(root) == {}


def test_syntax_error_is_reported_with_the_file(make_plugin):
    root = make_plugin("def broken(:\n")
    with pytest.raises(AirframeError, match="cannot read plugin.py"):
        used_permissions(root)
