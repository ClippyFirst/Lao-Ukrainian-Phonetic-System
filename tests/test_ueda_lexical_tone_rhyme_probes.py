import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lao" / "ueda-1994-lexical-tone-rhyme-probes.json"
SCHEMA = ROOT / "schemas" / "lao-ueda-lexical-tone-rhyme-probes.schema.json"


def load_probes():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert schema["type"] == "object"
    assert set(schema["required"]) == {"schema", "status", "source", "examples", "coverage", "runtime_policy"}
    assert data["schema"] == schema["properties"]["schema"]["const"]
    assert data["status"] == schema["properties"]["status"]["const"]
    assert len(data["examples"]) == schema["properties"]["examples"]["maxItems"]
    for row in data["examples"]:
        assert row["runtime_eligible"] is schema["properties"]["examples"]["items"]["properties"]["runtime_eligible"]["const"]
        assert row["project_ipa"] is None
        assert row["ukrainian_adaptation"] is None
        assert row["tone_category"] in schema["properties"]["examples"]["items"]["properties"]["tone_category"]["enum"]
    return data


def test_ueda_lexical_probes_cover_all_five_tone_labels_and_rhyme_classes():
    data = load_probes()
    rows = data["examples"]
    assert len(rows) == 9
    assert {row["tone_category"] for row in rows} == {
        "low-rising", "high-rising", "high-mid", "low-falling", "high-falling"
    }
    assert sum(row["rhyme_class"] == "plain" for row in rows) == 5
    assert sum(row["rhyme_class"] == "checked" and row["quantity"] == "long" for row in rows) == 2
    assert sum(row["rhyme_class"] == "checked" and row["quantity"] == "short" for row in rows) == 2
    assert len({row["id"] for row in rows}) == 9
    assert all(row["project_ipa"] is None for row in rows)
    assert all(row["ukrainian_adaptation"] is None for row in rows)
    assert all(row["runtime_eligible"] is False for row in rows)


def test_ueda_examples_preserve_profile_and_source_locators():
    data = load_probes()
    assert data["source"]["source_id"] == "SRC-UEDA"
    assert data["source"]["speaker_count"] == 1
    assert data["source"]["speaker_age_years"] == 46
    assert data["source"]["speaker_sex"] == "female"
    assert data["source"]["locality"] == "Haysok, central Vientiane"
    assert all("printed p.107" in row["source_locator"] or "printed p.108" in row["source_locator"] for row in data["examples"])
    assert data["coverage"]["tone_categories"] == [
        "low-rising", "high-rising", "high-mid", "low-falling", "high-falling"
    ]


def test_ueda_probes_do_not_promote_a_runtime_tone_or_surface_contour_rule():
    policy = load_probes()["runtime_policy"]
    assert policy["automatic_tone_assignment"] is False
    assert policy["automatic_surface_contour_selection"] is False
    assert policy["project_ipa_gold"] is False
    assert policy["ukrainian_mapping"] is False


def test_ueda_source_is_registered_and_examples_are_lexically_unique():
    data = load_probes()
    with (ROOT / "data" / "evidence" / "sources.csv").open(encoding="utf-8", newline="") as handle:
        source_ids = {row["source_id"] for row in csv.DictReader(handle)}
    assert data["source"]["source_id"] in source_ids
    assert len({row["source_form"] for row in data["examples"]}) == 9
