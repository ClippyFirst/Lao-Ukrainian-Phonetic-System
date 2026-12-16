import csv
import unittest
from unittest.mock import patch

from lao_ukrainian.data import load_registry
from lao_ukrainian.parser import parse_syllable
from lao_ukrainian.phonology import classify_syllable_type, connected_speech_tone_variants, determine_tone, phonologize
from lao_ukrainian.phonetic_result import from_phonology
from lao_ukrainian.target import practical_from_ipa, rank_ukrainian_candidates
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "lao"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


class ToneRuleContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rules = rows("tone_rules.csv")
        cls.claims = {row["claim_id"]: row for row in rows("../evidence/claims.csv")}
        cls.sources = {row["source_id"] for row in rows("../evidence/sources.csv")}

    def test_rule_ids_and_condition_values_are_valid(self):
        ids = [row["rule_id"] for row in self.rules]
        self.assertEqual(len(ids), len(set(ids)), "tone rule IDs must be unique")
        for row in self.rules:
            with self.subTest(rule_id=row["rule_id"]):
                self.assertIn(row["class"], {"high", "middle", "low"})
                self.assertIn(row["syllable_type"], {"live", "dead", "*"})
                self.assertIn(row["length"], {"short", "long", "*"})
                self.assertIn(row["tone_mark"], {"none", "mai_ek", "mai_tho", "mai_ti", "mai_catawa"})
                self.assertIn(row["status"], {"well-supported", "analysis-dependent", "proposed", "not-established"})
                self.assertTrue(row["profile"].strip())
                # The resolver supports exact, class+syllable-type wildcard-length,
                # and class-wide wildcard rules, but not wildcard syllable type
                # with a specific length.
                self.assertFalse(row["syllable_type"] == "*" and row["length"] != "*")

    def test_every_tone_rule_resolves_to_a_claim_and_registered_sources(self):
        for row in self.rules:
            with self.subTest(rule_id=row["rule_id"]):
                self.assertIn(row["evidence_id"], self.claims)
                source_ids = {
                    value for value in self.claims[row["evidence_id"]]["evidence_ids"].split(";")
                    if value
                }
                self.assertTrue(source_ids, row["evidence_id"])
                self.assertLessEqual(source_ids, self.sources)

    def test_short_open_monophthong_is_not_misclassified_as_checked(self):
        registry = load_registry()
        parsed = parse_syllable("ກະ", registry)
        self.assertIsNotNone(parsed["vowel"])
        self.assertEqual(parsed["vowel"]["length"], "short")
        self.assertIsNone(classify_syllable_type(parsed["vowel"], None, registry))
        _ipa, rules, status, tone = phonologize(parsed, registry)
        self.assertIsNone(tone)
        self.assertEqual(status, "ANALYSIS DEPENDENT")
        self.assertEqual(rules, ["TONE-NOT-ESTABLISHED-FOR-COMBINATION"])

    def test_long_open_and_short_checked_rhymes_keep_their_distinct_classes(self):
        registry = load_registry()
        long_open = parse_syllable("ກາ", registry)
        short_checked = parse_syllable("ກັກ", registry)
        self.assertEqual(classify_syllable_type(long_open["vowel"], None, registry), "live")
        self.assertEqual(classify_syllable_type(short_checked["vowel"], short_checked["coda"], registry), "dead")

    def test_connected_speech_variants_preserve_lexical_tone_category(self):
        self.assertEqual(
            connected_speech_tone_variants("low-rising", non_final_connected=True),
            ("˨˦", "˨˧", "˨˨"),
        )
        self.assertEqual(connected_speech_tone_variants("low-rising"), ())
        self.assertEqual(
            connected_speech_tone_variants("high-rising", non_final_connected=True),
            (),
        )

    def test_phonology_reuses_supplied_registry_without_reloading_csv(self):
        registry = load_registry()
        parsed = parse_syllable("ຂາ", registry)
        with (
            patch(
                "lao_ukrainian.phonology.load_registry",
                side_effect=AssertionError("registry should be reused"),
            ),
            patch(
                "lao_ukrainian.target.load_registry",
                side_effect=AssertionError("target adapter should reuse registry"),
            ),
        ):
            self.assertEqual(classify_syllable_type(parsed["vowel"], None, registry), "live")
            ipa, rules, status, tone = phonologize(parsed, registry)
            typed = from_phonology(
                ipa, vowel_length=parsed["vowel"]["length"], tone=tone,
                provenance=tuple(rules),
            )
            self.assertEqual(practical_from_ipa(typed, registry), "к'а")
            rank_ukrainian_candidates(typed, registry)
        self.assertEqual(ipa, "kʰaː")
        self.assertIn("VNT-H-LIVE-NONE", rules)
        self.assertEqual(status, "well-supported")
        self.assertEqual(tone, "low-rising")

    def test_declared_matrix_has_no_ambiguous_winner(self):
        marks = {"none", "mai_ek", "mai_tho", "mai_ti", "mai_catawa"}
        for cls in ("high", "middle", "low"):
            for syllable_type in ("live", "dead"):
                for length in ("short", "long"):
                    for mark in marks:
                        with self.subTest(cls=cls, syllable_type=syllable_type, length=length, mark=mark):
                            candidates = [
                                row for row in self.rules
                                if row["class"] == cls
                                and row["tone_mark"] == mark
                                and row["syllable_type"] in {syllable_type, "*"}
                                and row["length"] in {length, "*"}
                            ]
                            if not candidates:
                                continue
                            priority = max(
                                (row["syllable_type"] != "*") * 2 + (row["length"] != "*")
                                for row in candidates
                            )
                            winners = [
                                row for row in candidates
                                if (row["syllable_type"] != "*") * 2 + (row["length"] != "*") == priority
                            ]
                            self.assertEqual(
                                len(winners), 1,
                                "each supported combination must have one most-specific rule",
                            )

    def test_unknown_or_unclassified_coda_does_not_inherit_open_rhyme_tone(self):
        registry = load_registry()
        vowel = {"length": "long", "ipa": "aː"}
        for coda, custom_registry in (
            ("?", registry),
            ("ກ", {
                **registry,
                "consonants": {
                    **registry["consonants"],
                    "ກ": {**registry["consonants"]["ກ"], "ipa_final": ""},
                },
            }),
        ):
            with self.subTest(coda=coda):
                self.assertIsNone(classify_syllable_type(vowel, coda, custom_registry))
                tone, status, rules = determine_tone(
                    "ຂ", vowel, coda, None, registry=custom_registry
                )
                self.assertIsNone(tone)
                self.assertEqual(status, "ANALYSIS DEPENDENT")
                self.assertEqual(rules, ["TONE-NOT-ESTABLISHED-FOR-COMBINATION"])

    def test_unresolved_rhyme_cannot_match_a_wildcard_tone_rule(self):
        registry = load_registry()
        wildcard_rule = {
            "rule_id": "TEST-UNSAFE-WILDCARD",
            "class": "high",
            "syllable_type": "*",
            "length": "*",
            "tone_mark": "none",
            "tone": "low-rising",
            "status": "well-supported",
        }
        custom_registry = {
            **registry,
            "tone_rules": [*registry["tone_rules"], wildcard_rule],
        }
        unresolved_cases = (
            ({"length": "long", "ipa": "aː"}, "?"),
            ({"length": "short", "ipa": "a"}, None),
        )
        for vowel, coda in unresolved_cases:
            with self.subTest(vowel=vowel, coda=coda):
                tone, status, rules = determine_tone(
                    "ຂ", vowel, coda, None, registry=custom_registry
                )
                self.assertIsNone(tone)
                self.assertEqual(status, "ANALYSIS DEPENDENT")
                self.assertEqual(rules, ["TONE-NOT-ESTABLISHED-FOR-COMBINATION"])


if __name__ == "__main__":
    unittest.main()
