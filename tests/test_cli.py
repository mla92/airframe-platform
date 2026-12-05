from airframe import __version__
from airframe.cli import main


def test_version(capsys):
    assert main(["version"]) == 0
    assert capsys.readouterr().out.strip() == f"airframe {__version__}"


def test_info(make_plugin, capsys):
    root = make_plugin("")
    assert main(["info", str(root)]) == 0
    out = capsys.readouterr().out
    assert "demo-plugin" in out
    assert "sdk pinned:    1.0.0" in out


def test_check_ok(make_plugin, capsys):
    root = make_plugin("")
    assert main(["check", str(root)]) == 0
    assert capsys.readouterr().out.splitlines()[-1] == "OK"


def test_check_fails_when_pin_does_not_match(make_plugin, capsys):
    root = make_plugin("", manifest='name = "demo-plugin"\nsdk = "0.9.0"\n')
    assert main(["check", str(root)]) == 1
    assert "pins sdk 0.9.0" in capsys.readouterr().out


def test_missing_manifest_is_a_clear_error(tmp_path, capsys):
    assert main(["check", str(tmp_path)]) == 2
    assert "airframe.toml not found" in capsys.readouterr().err
