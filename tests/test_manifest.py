import pytest

from airframe.errors import ManifestError
from airframe.manifest import find_root, load_manifest


def test_load_manifest(tmp_path):
    (tmp_path / "airframe.toml").write_text('name = "demo"\nsdk = "1.0.0"\n', encoding="utf-8")
    manifest = load_manifest(tmp_path)
    assert manifest.name == "demo"
    assert manifest.sdk == "1.0.0"


def test_missing_file(tmp_path):
    with pytest.raises(ManifestError, match="not found"):
        load_manifest(tmp_path)


@pytest.mark.parametrize("text, key", [('sdk = "1.0.0"\n', "name"), ('name = "demo"\n', "sdk")])
def test_missing_key(tmp_path, text, key):
    (tmp_path / "airframe.toml").write_text(text, encoding="utf-8")
    with pytest.raises(ManifestError, match=f"'{key}' is required"):
        load_manifest(tmp_path)


def test_bad_toml(tmp_path):
    (tmp_path / "airframe.toml").write_text("name = ", encoding="utf-8")
    with pytest.raises(ManifestError, match="not valid TOML"):
        load_manifest(tmp_path)


def test_load_permissions(tmp_path):
    (tmp_path / "airframe.toml").write_text(
        'name = "demo"\nsdk = "2.0.0"\npermissions = ["tickets:write", "logs:read", "logs:read"]\n',
        encoding="utf-8",
    )
    assert load_manifest(tmp_path).permissions == ("logs:read", "tickets:write")


def test_permissions_default_to_none(tmp_path):
    (tmp_path / "airframe.toml").write_text('name = "demo"\nsdk = "2.0.0"\n', encoding="utf-8")
    assert load_manifest(tmp_path).permissions == ()


def test_unknown_permission_is_named(tmp_path):
    (tmp_path / "airframe.toml").write_text(
        'name = "demo"\nsdk = "2.0.0"\npermissions = ["logs:write"]\n', encoding="utf-8"
    )
    with pytest.raises(ManifestError, match="unknown permission 'logs:write'"):
        load_manifest(tmp_path)


def test_permissions_must_be_a_list(tmp_path):
    (tmp_path / "airframe.toml").write_text(
        'name = "demo"\nsdk = "2.0.0"\npermissions = "logs:read"\n', encoding="utf-8"
    )
    with pytest.raises(ManifestError, match="must be a list"):
        load_manifest(tmp_path)


def test_find_root_walks_up(tmp_path):
    (tmp_path / "airframe.toml").write_text('name = "demo"\nsdk = "1.0.0"\n', encoding="utf-8")
    nested = tmp_path / "tests" / "deep"
    nested.mkdir(parents=True)
    assert find_root(nested) == tmp_path.resolve()
