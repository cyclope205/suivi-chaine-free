import json
from pathlib import Path

COMPONENT = Path(__file__).parent.parent / "custom_components" / "suivi_chaine_free"


def _keys(data, prefix=""):
    if not isinstance(data, dict):
        return {prefix}
    return set().union(*(_keys(value, f"{prefix}.{key}") for key, value in data.items()))


def _load(path):
    return json.loads((COMPONENT / path).read_text(encoding="utf-8"))


def test_translations_have_the_same_keys():
    expected = _keys(_load("strings.json"))
    assert _keys(_load("translations/en.json")) == expected
    assert _keys(_load("translations/fr.json")) == expected
