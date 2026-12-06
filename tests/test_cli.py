from airframe import __version__
from airframe.cli import main

NOTIFY_PLUGIN = """
    from airframe import operation

    @operation
    def send(ctx):
        ctx.notify.send("ops", "hello")
"""


def test_version(capsys):
    assert main(["version"]) == 0
    assert capsys.readouterr().out.strip() == f"airframe {__version__}"


def test_info(make_plugin, capsys):
    root = make_plugin("", permissions=["logs:read"])
    assert main(["info", str(root)]) == 0
    out = capsys.readouterr().out
    assert "demo-plugin" in out
    assert "sdk pinned:    2.0.0" in out
    assert "permissions:   logs:read" in out


def test_check_ok(make_plugin, capsys):
    root = make_plugin("")
    assert main(["check", str(root)]) == 0
    assert capsys.readouterr().out.splitlines()[-1] == "OK"


def test_check_fails_when_pin_does_not_match(make_plugin, capsys):
    root = make_plugin("", sdk="0.9.0")
    assert main(["check", str(root)]) == 1
    assert "pins sdk 0.9.0" in capsys.readouterr().out


def test_check_fails_for_used_but_not_declared(make_plugin, capsys):
    root = make_plugin(NOTIFY_PLUGIN)
    assert main(["check", str(root)]) == 1
    out = capsys.readouterr().out
    assert "FAIL used but not declared: notify:send (plugin.py:" in out
    assert "1 problem found." in out


def test_check_fails_for_declared_but_not_used(make_plugin, capsys):
    root = make_plugin(NOTIFY_PLUGIN, permissions=["notify:send", "tickets:write"])
    assert main(["check", str(root)]) == 1
    assert "FAIL declared but not used: tickets:write" in capsys.readouterr().out


def test_check_passes_when_declared_and_used_match(make_plugin, capsys):
    root = make_plugin(NOTIFY_PLUGIN, permissions=["notify:send"])
    assert main(["check", str(root)]) == 0


def test_missing_manifest_is_a_clear_error(tmp_path, capsys):
    assert main(["check", str(tmp_path)]) == 2
    assert "airframe.toml not found" in capsys.readouterr().err
