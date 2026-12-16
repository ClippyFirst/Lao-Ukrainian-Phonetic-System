"""Source-registry contract for the LDC Babel Lao audio candidate.

The catalog entry is a research lead, not an enabled runtime dependency or IPA gold.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_ldc_babel_lao_source_is_profiled_and_access_gated():
    with (ROOT / "data" / "evidence" / "sources.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))

    ids = [row["source_id"] for row in rows]
    assert len(ids) == len(set(ids))
    source = next(row for row in rows if row["source_id"] == "SRC-LDC-BABEL-LAO-2017")

    assert source["url"] == "https://catalog.ldc.upenn.edu/LDC2017S08"
    assert "207 hours" in source["scope"]
    assert "Vientiane-region" in source["scope"]
    assert "LDC access agreement" in source["scope"]
    assert "not IPA labels" in source["scope"]
    assert "U.S. Government" in source["scope"]

def test_ldc_babel_lao_source_has_scoped_phonemic_metadata_and_license_gate():
    with (ROOT / "data" / "evidence" / "sources.csv").open(encoding="utf-8", newline="") as stream:
        sources = list(csv.DictReader(stream))
    with (ROOT / "data" / "evidence" / "claims.csv").open(encoding="utf-8", newline="") as stream:
        claims = list(csv.DictReader(stream))

    source_ids = {row["source_id"] for row in sources}
    source = next(row for row in sources if row["source_id"] == "SRC-LDC-BABEL-LAO-2017")
    agreement = next(row for row in sources if row["source_id"] == "SRC-LDC-LAO-NONMEMBER-AGREEMENT")
    claim_map = {row["claim_id"]: row for row in claims}
    corpus_claim = claim_map["CLM-LAO-LDC-BABEL-2017-CORPUS-SCOPE"]
    rights_claim = claim_map["CLM-LAO-LDC-BABEL-2017-NONMEMBER-RIGHTS"]

    assert "207 hours" in source["scope"]
    assert "Vientiane-region" in source["scope"]
    assert "LDC access agreement" in source["scope"]
    assert "not IPA labels" in source["scope"]
    assert "U.S. Government" in source["scope"]
    assert agreement["year"] == "undated"
    assert agreement["url"] == "https://catalog.ldc.upenn.edu/license/iarpa-babel-lao-agreement-non-member.pdf"
    assert "non-commercial" in agreement["scope"]
    assert "redistributed" in agreement["scope"]

    assert corpus_claim["status"] == "established_scoped"
    assert set(corpus_claim["evidence_ids"].split(";")) == {"SRC-LDC-BABEL-LAO-2017", "SRC-LDC-LAO-LSP"}
    assert "X-SAMPA" in corpus_claim["claim"]
    assert "six-tone" in corpus_claim["claim"]
    assert "not" in corpus_claim["claim"].lower() and "F0" in corpus_claim["claim"]

    assert rights_claim["status"] == "established_scoped"
    assert set(rights_claim["evidence_ids"].split(";")) == {"SRC-LDC-LAO-NONMEMBER-AGREEMENT", "SRC-LDC-BABEL-LAO-2017"}
    assert "non-commercial" in rights_claim["claim"]
    assert "prohibits" in rights_claim["claim"]
    assert {"SRC-LDC-BABEL-LAO-2017", "SRC-LDC-LAO-NONMEMBER-AGREEMENT"} <= source_ids
