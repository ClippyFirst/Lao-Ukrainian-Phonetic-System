import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lao" / "lexical_tone_rhyme_probes.json"
SCHEMA = ROOT / "schemas" / "lao-lexical-tone-rhyme-probes.schema.json"


def test_cole_lexical_probes_preserve_source_forms_and_context():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert data["schema"] == schema["properties"]["schema"]["const"]
    probes = {x["id"]: x for x in data["lexical_probes"]}
    assert set(probes) == {"COLE-LAO-LEN-001", "COLE-LAO-LEN-002", "COLE-LAO-TONE-001", "COLE-LAO-TONE-002"}
    assert probes["COLE-LAO-TONE-001"]["members"][0]["source_form"] == "pâː"
    assert probes["COLE-LAO-TONE-001"]["members"][1]["source_form"] == "pāː"
    assert probes["COLE-LAO-TONE-002"]["rhyme_context"].startswith("short checked")
    assert all(x["ipa"] is None and x["ukrainian_adaptation"] is None for x in probes.values())


def test_osatananda_rhyme_distribution_is_kept_as_secondary_source_report():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    rows = {x["rhyme_shape"]: x for x in data["secondary_distribution_reports"]}
    assert rows["CVV"]["tone_categories"] == ["low", "mid", "high", "mid-fall", "high-fall"]
    assert rows["CVSon"]["tone_categories"] == ["low", "mid", "high", "mid-fall", "high-fall"]
    assert rows["CVVObs"]["tone_categories"] == ["mid-fall", "high-fall"]
    assert rows["CVObs"]["tone_categories"] == ["high", "mid"]
    assert rows["CV"]["tone_categories"] == ["mid"]
    assert all(x["status"] == "SECONDARY_REPORT_NOT_PRIMARY_TEXT" for x in rows.values())


def test_lao_lexical_probes_never_become_runtime_or_ipa_gold():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["runtime_policy"] == {
        "automatic_tone_assignment": False, "ipa_gold": False, "ukrainian_mapping": False
    }
    assert data["status"] == "SOURCE_REPORTED_LEXICAL_PROBES_NOT_IPA_GOLD"
