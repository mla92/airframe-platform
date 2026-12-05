import textwrap
from pathlib import Path

import pytest


@pytest.fixture
def make_plugin(tmp_path):
    """Create a plugin folder. Returns the folder path."""

    def build(source: str, permissions=(), sdk: str = "2.0.0", extra_files=None):
        declared = ", ".join(f'"{name}"' for name in permissions)
        manifest = f'name = "demo-plugin"\nsdk = "{sdk}"\npermissions = [{declared}]\n'
        (tmp_path / "airframe.toml").write_text(manifest, encoding="utf-8")
        (tmp_path / "plugin.py").write_text(textwrap.dedent(source), encoding="utf-8")
        for name, text in (extra_files or {}).items():
            (tmp_path / name).write_text(textwrap.dedent(text), encoding="utf-8")
        return Path(tmp_path)

    return build
