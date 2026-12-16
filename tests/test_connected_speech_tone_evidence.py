import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lao" / "connected_speech_tone_evidence.json"
SCHEMA = ROOT / "schemas" / "lao-connected-speech-tone-evidence.schema.json"


def test_yanagimura_contextual_tone_matrix_covers_all_25_ordered_pairs():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert data["schema"] == schema["properties"]["schema"]["const"]
    pairs = {(x["preceding_tone"], x["following_tone"]) for x in data["pair_coverage"]}
    tones = {"T1", "T2", "T3", "T4", "T5"}
    assert pairs == {(a, b) for a in tones for b in tones}
    assert len(data["pair_coverage"]) == 25
    assert all(x["numeric_contour"] == "NOT_REPRODUCED" for x in data["pair_coverage"])


def test_yanagimura_aggregate_effects_keep_direction_and_magnitude_distinct():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    findings = data["aggregate_findings"]
    assert findings["carryover"]["direction"] == "ASSIMILATORY"
    assert findings["carryover"]["pooled_f0_difference_hz"] == {
        "second_syllable_onset": 51, "vowel_onset": 29,
        "vowel_midpoint": 11, "vowel_offset": 4
    }
    assert findings["anticipatory"]["direction"] == "MOSTLY_DISSIMILATORY"
    assert findings["anticipatory"]["pooled_f0_difference_hz_max"] == 4
    assert data["study_scope"]["utterances_analyzed"] + data["study_scope"]["excluded_utterances"] == data["study_scope"]["utterances_collected"]


def test_connected_speech_evidence_never_becomes_a_surface_tone_rule():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    policy = data["runtime_policy"]
    assert policy["automatic_contour_selection"] is False
    assert policy["lexical_tone_reclassification"] is False
    assert policy["universal_sandhi_rule"] is False
    assert policy["project_ipa_gold"] is False
    assert policy["ukrainian_mapping"] is False
    assert data["status"] == "SOURCE_SCOPED_CONTEXTUAL_F0_EVIDENCE_NOT_SURFACE_CONTOUR_GOLD"


def test_connected_speech_source_is_registered():
    with (ROOT / "data" / "evidence" / "sources.csv").open(encoding="utf-8", newline="") as f:
        ids = {row["source_id"] for row in csv.DictReader(f)}
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["source"]["source_id"] in ids
