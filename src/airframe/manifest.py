"""Read the plugin manifest, airframe.toml."""

from dataclasses import dataclass
from pathlib import Path
import tomllib

from .errors import ManifestError
from .permissions import ALL

MANIFEST_NAME = "airframe.toml"


@dataclass(frozen=True)
class Manifest:
    root: Path
    name: str
    sdk: str
    permissions: tuple[str, ...] = ()


def find_root(start=None) -> Path:
    """Return the nearest folder (start or a parent) that has an airframe.toml."""
    here = Path(start if start is not None else Path.cwd()).resolve()
    for folder in (here, *here.parents):
        if (folder / MANIFEST_NAME).is_file():
            return folder
    raise ManifestError(f"{MANIFEST_NAME} not found in {here} or any parent folder")


def load_manifest(root) -> Manifest:
    root = Path(root)
    path = root / MANIFEST_NAME
    if not path.is_file():
        raise ManifestError(f"{path} not found")
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as err:
        raise ManifestError(f"{MANIFEST_NAME} is not valid TOML: {err}") from err
    return Manifest(
        root=root,
        name=_text(data, "name"),
        sdk=_text(data, "sdk"),
        permissions=_permissions(data),
    )


def _permissions(data: dict) -> tuple[str, ...]:
    value = data.get("permissions", [])
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ManifestError(
            f'{MANIFEST_NAME}: \'permissions\' must be a list of text values, for example ["logs:read"]'
        )
    for name in value:
        if name not in ALL:
            raise ManifestError(
                f"{MANIFEST_NAME}: unknown permission '{name}'. Known permissions: {', '.join(sorted(ALL))}"
            )
    return tuple(sorted(set(value)))


def _text(data: dict, key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ManifestError(f"{MANIFEST_NAME}: '{key}' is required and must be text")
    return value.strip()
