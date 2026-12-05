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


def test_find_root_walks_up(tmp_path):
    (tmp_path / "airframe.toml").write_text('name = "demo"\nsdk = "1.0.0"\n', encoding="utf-8")
    nested = tmp_path / "tests" / "deep"
    nested.mkdir(parents=True)
    assert find_root(nested) == tmp_path.resolve()
