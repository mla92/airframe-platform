"""Find the permissions a plugin uses by reading its source code."""

import ast
from pathlib import Path

from .errors import AirframeError
from .permissions import CATALOG

SKIPPED_FOLDERS = {"tests", "tools", "build", "dist", "venv", "__pycache__"}


def used_permissions(root) -> dict[str, list[str]]:
    """Return {permission: ["file.py:line", ...]} for the plugin's own source files.

    It looks for calls shaped like <name>.<service>.<method>(...), for example
    ctx.logs.read(...). The name does not matter, so calls inside helper functions
    are found too. It does not follow a service that was stored in a variable first.
    """
    root = Path(root)
    found: dict[str, list[str]] = {}
    for path in sorted(root.rglob("*.py")):
        relative = path.relative_to(root)
        if _skip(relative):
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except SyntaxError as err:
            raise AirframeError(f"cannot read {relative.as_posix()}: {err.msg} (line {err.lineno})") from err
        for node in ast.walk(tree):
            permission = _permission_of(node)
            if permission:
                found.setdefault(permission, []).append(f"{relative.as_posix()}:{node.lineno}")
    return found


def _skip(relative: Path) -> bool:
    folders = relative.parts[:-1]
    if any(part in SKIPPED_FOLDERS or part.startswith(".") for part in folders):
        return True
    return relative.name == "conftest.py" or relative.name.startswith("test_")


def _permission_of(node):
    if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
        return None
    service = node.func.value
    if not isinstance(service, ast.Attribute):
        return None
    return CATALOG.get(f"{service.attr}.{node.func.attr}")
