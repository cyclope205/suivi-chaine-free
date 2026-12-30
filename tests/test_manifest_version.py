import json
from pathlib import Path

ROOT = Path(__file__).parent.parent
COMPONENT = ROOT / "custom_components" / "suivi_chaine_free"


def _version():
    return json.loads((COMPONENT / "manifest.json").read_text(encoding="utf-8"))["version"]


def test_card_url_uses_manifest_version():
    assert f"suivi-chaine-free-card.js?v={_version()}" in (COMPONENT / "__init__.py").read_text(
        encoding="utf-8"
    )


def test_changelog_has_manifest_version():
    assert f"## {_version()}" in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
