import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lao"
TONE = DATA / "tone_rhyme_evidence.json"
LABIAL = DATA / "ukrainian_labialization_policy.json"


def test_tone_rhyme_evidence_keeps_five_and_six_tone_sources_separate():
    matrix = json.loads(TONE.read_text(encoding="utf-8"))
    rows = {row["id"]: row for row in matrix["evidence_layers"]}
    assert len(rows) == len(matrix["evidence_layers"])
    assert rows["UEDA-PLAIN-RHYMES-ALL-FIVE"]["tone_categories"] == [
        "low-rising", "high-rising", "high-mid", "low-falling", "high-falling"
    ]
    assert rows["UEDA-CHECKED-LONG-ONLY-FALLING"]["tone_categories"] == [
        "low-falling", "high-falling"
    ]
    assert rows["UEDA-CHECKED-SHORT-RISING-LEVEL"]["tone_categories"] == [
        "high-rising", "high-mid"
    ]
    assert rows["ERICKSON-SIX-TONE-GLOTTAL"]["tone_count"] == 2
    assert rows["ERICKSON-SIX-TONE-OTHER-STOPS"]["tone_count"] == 4
    assert rows["ERICKSON-SIX-TONE-OPEN"]["tone_count"] == 6
    assert "not lexical examples" in matrix["interpretation_boundary"].lower()


def test_tone_rhyme_rows_resolve_to_registered_primary_sources():
    matrix = json.loads(TONE.read_text(encoding="utf-8"))
    with (ROOT / "data" / "evidence" / "sources.csv").open(encoding="utf-8", newline="") as f:
        sources = {row["source_id"]: row for row in csv.DictReader(f)}
    used = {row["source_id"] for row in matrix["evidence_layers"]}
    used.update(row["source_id"] for row in matrix["phonotactic_constraints"])
    assert used == {"SRC-UEDA", "SRC-ERICKSON-LAO-2001"}
    assert used <= set(sources)
    erickson = sources["SRC-ERICKSON-LAO-2001"]
    assert erickson["year"] == "2001"
    assert erickson["type"] == "conference_proceedings_chapter"
    assert erickson["url"].endswith("/pdf4/erickson2001origins.pdf")
    assert "pp. 135–148" in erickson["scope"]


def test_labialization_policy_preserves_segment_count_and_withholds_unit_targets():
    policy = json.loads(LABIAL.read_text(encoding="utf-8"))
    by_type = {row["input_type"]: row for row in policy["ukrainian_target_policy"]}
    assert by_type["independent IPA /w/ glide or coda"]["status"] == "MAPPED_BY_EXISTING_SEGMENT_POLICY"
    assert by_type["unit labialized consonant /Cʷ/"]["status"] == "NOT_ADJUDICATED"
    assert by_type["phonological sequence /Cw/"]["status"] == "CONTEXT_AND_LEXEME_REQUIRED"
    assert by_type["written C + ວ sequence without resolved phonological analysis"]["status"] == "WITHHELD"
    assert "«Cв»" in by_type["unit labialized consonant /Cʷ/"]["prohibition"]
    assert all("No " in item or "no " in item for item in policy["non_goals"])


def test_labialization_policy_source_conflict_is_not_collapsed():
    policy = json.loads(LABIAL.read_text(encoding="utf-8"))
    source_ids = {row["source_id"] for row in policy["source_analyses"]}
    assert source_ids == {"SRC-UEDA", "SRC-ERICKSON-LAO-2001"}
    assert len(policy["source_analyses"]) == 2
    assert "unit phonemes" in policy["source_analyses"][0]["analysis"] or "unit phonemes" in policy["source_analyses"][1]["analysis"]
    assert any("no phonological consonant clusters" in row["analysis"] for row in policy["source_analyses"])
