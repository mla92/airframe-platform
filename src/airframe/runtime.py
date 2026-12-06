"""Load a plugin and call its operations."""

import importlib.util
import sys
from pathlib import Path

from .errors import OperationError, PermissionDenied
from .manifest import Manifest
from .permissions import CATALOG, SERVICES


def operation(func):
    """Mark a function as a plugin operation. It receives a context as its first argument."""
    func.airframe_operation = True
    return func


class _Service:
    """One platform service as seen by a plugin, for example ctx.logs."""

    def __init__(self, name, backend, allow):
        self._name = name
        self._backend = backend
        self._allow = allow

    def __getattr__(self, method):
        permission = CATALOG.get(f"{self._name}.{method}")
        if permission is None:
            raise AttributeError(f"service '{self._name}' has no method '{method}'")
        target = getattr(self._backend, method)

        def call(*args, **kwargs):
            self._allow(permission)
            return target(*args, **kwargs)

        return call


class Context:
    """What an operation receives: one attribute per platform service."""

    def __init__(self, backends, allow):
        for name in SERVICES:
            setattr(self, name, _Service(name, backends[name], allow))


class Runtime:
    def __init__(self, manifest: Manifest, backends: dict):
        self.manifest = manifest
        self._backends = backends
        self._operations = _load_operations(manifest.root)

    def operations(self) -> list[str]:
        return sorted(self._operations)

    def call(self, name: str, **kwargs):
        try:
            func = self._operations[name]
        except KeyError:
            raise OperationError(
                f"plugin '{self.manifest.name}' has no operation '{name}'"
            ) from None
        return func(Context(self._backends, self._allow), **kwargs)

    def _allow(self, permission: str) -> None:
        if permission not in self.manifest.permissions:
            raise PermissionDenied(
                f"plugin '{self.manifest.name}' used '{permission}' but did not declare it. "
                f'Add "{permission}" to permissions in airframe.toml.'
            )


def _load_operations(root: Path) -> dict:
    path = root / "plugin.py"
    if not path.is_file():
        raise OperationError(f"{path} not found")
    sys.path.insert(0, str(root))
    try:
        spec = importlib.util.spec_from_file_location("airframe_plugin", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    finally:
        sys.path.remove(str(root))
    return {
        name: item
        for name, item in vars(module).items()
        if callable(item) and getattr(item, "airframe_operation", False)
    }
