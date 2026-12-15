import unittest

from lao_ukrainian import analyze, spellout_cardinal, expand_numeric_tokens, NumericContextRequired


class TestNumericSpellout(unittest.TestCase):
    def test_mixed_text_cardinal_tokens_expand_before_ipa(self):
        result = analyze("ຂາ 31 ປີ")
        self.assertEqual(result.numeric_expansion["status"], "EXPANDED")
        self.assertEqual(result.numeric_expansion["tokens"][0]["source"], "31")
        self.assertEqual(result.numeric_expansion["tokens"][0]["spoken_form"], "ສາມ\u200bສິບ\u200bເອັດ")
        self.assertEqual(result.input, "ຂາ 31 ປີ")

    def test_mixed_text_date_is_not_guessed_as_a_cardinal(self):
        result = analyze("ຂາ 2026-12-15")
        self.assertEqual(result.numeric_expansion["status"], "CONTEXT_REQUIRED")
        self.assertEqual(result.status, "PARTIAL")

    def test_currency_percentage_and_malformed_groups_require_context(self):
        source = "price $12 and 20% and 12,34"
        expanded, records = expand_numeric_tokens(source)
        self.assertEqual(expanded, source)
        self.assertEqual([item["status"] for item in records], ["CONTEXT_REQUIRED", "CONTEXT_REQUIRED", "INVALID"])

    def test_valid_grouped_decimal_expands_as_one_number(self):
        expanded, records = expand_numeric_tokens("sum 1,234.56")
        self.assertIn("ພັນ", expanded)
        self.assertEqual(records[0]["source"], "1,234.56")

    def test_urls_identifiers_ordinals_units_and_math_require_context(self):
        source = "price $12 and 20% and 12,34 #7 1st 5kg 3+4 USD 10 https://x.test/9 user123@example.com @user123"
        expanded, records = expand_numeric_tokens(source)
        self.assertEqual(expanded, source)
        self.assertEqual(len(records), 11)
        self.assertTrue(all(item["status"] in {"CONTEXT_REQUIRED", "INVALID"} for item in records))

    def test_all_ten_lao_digit_graphemes_have_spellout_forms(self):
        expected = ["ສູນ", "ໜຶ່ງ", "ສອງ", "ສາມ", "ສີ່", "ຫ້າ", "ຫົກ", "ເຈັດ", "ແປດ", "ເກົ້າ"]
        self.assertEqual([spellout_cardinal(str(i)) for i in range(10)], expected)
        native = "".join(chr(0x0ED0 + i) for i in range(10))
        self.assertEqual([spellout_cardinal(ch) for ch in native], expected)

    def test_foreign_or_mixed_digit_scripts_are_not_silently_reinterpreted(self):
        for token in ("١٢", "1໑", "²"):
            with self.subTest(token=token):
                with self.assertRaises(NumericContextRequired):
                    spellout_cardinal(token)

    def test_native_and_ascii_digits_share_cardinal_rules(self):
        self.assertEqual(spellout_cardinal("໑໑"), "ສິບ\u200bເອັດ")
        self.assertEqual(spellout_cardinal("11"), "ສິບ\u200bເອັດ")
        self.assertEqual(spellout_cardinal("21"), "ຊາວ\u200bເອັດ")
        self.assertEqual(spellout_cardinal("31"), "ສາມ\u200bສິບ\u200bເອັດ")
        self.assertEqual(spellout_cardinal("99"), "ເກົ້າ\u200bສິບ\u200bເກົ້າ")

    def test_place_value_composition(self):
        self.assertEqual(spellout_cardinal("໑໒໓"), "ໜຶ່ງ\u200bຮ້ອຍ\u200bຊາວ\u200bສາມ")
        self.assertEqual(spellout_cardinal("1000"), "ໜຶ່ງ\u200bພັນ")

    def test_decimal_digits_are_spelled_individually_after_decimal_marker(self):
        self.assertEqual(spellout_cardinal("1.05"), "ໜຶ່ງ\u200bຈຸດ\u200bສູນ\u200bຫ້າ")

    def test_negative_number_uses_locale_word(self):
        self.assertEqual(spellout_cardinal("-12"), "ລົບ\u200bສິບ\u200bສອງ")

    def test_date_like_token_requires_context_instead_of_guessing_cardinal(self):
        with self.assertRaises(NumericContextRequired):
            spellout_cardinal("2026-12-15")

    def test_invalid_grouping_is_rejected(self):
        with self.assertRaises(ValueError):
            spellout_cardinal("12,34")

    def test_numeric_input_enters_the_normal_ipa_first_analysis_pipeline(self):
        result = analyze("໑໑")
        self.assertEqual(result.numeric_expansion["spoken_form"], "ສິບ\u200bເອັດ")
        self.assertTrue(result.syllables)
        self.assertEqual(result.input, "໑໑")
        self.assertIn("NUMERIC_SPELLOUT:CLDR-RBNF-lo", result.warnings[0])

    def test_date_like_input_is_not_silently_passed_through(self):
        result = analyze("2026-12-15")
        self.assertEqual(result.numeric_expansion["status"], "CONTEXT_REQUIRED")
        self.assertEqual(result.status, "PARTIAL")


class TestNumericSpelloutBoundaries(unittest.TestCase):
    def test_numeric_prefix_hyphenated_identifier_is_not_spelled_out(self):
        source = "123-ABC and ABC-123"
        expanded, records = expand_numeric_tokens(source)
        self.assertEqual(expanded, source)
        self.assertEqual(records[0]["status"], "CONTEXT_REQUIRED")
        self.assertEqual(records[0]["reason"], "hyphenated_identifier")

    def test_spaced_date_and_range_are_not_spelled_as_separate_cardinals(self):
        source = "date 12 / 15 / 2026 and range 3 - 4"
        expanded, records = expand_numeric_tokens(source)
        self.assertEqual(expanded, source)
        self.assertEqual([item["status"] for item in records], ["CONTEXT_REQUIRED", "CONTEXT_REQUIRED"])

    def test_repeated_or_mixed_signs_require_context(self):
        for token in ("--1", "---1", "-+1", "+-1", "−1"):
            with self.subTest(token=token):
                with self.assertRaises(NumericContextRequired):
                    spellout_cardinal(token)

    def test_cldr_place_value_boundaries(self):
        cases = {
            "10": "ສິບ",
            "11": "ສິບ\u200bເອັດ",
            "20": "ຊາວ",
            "21": "ຊາວ\u200bເອັດ",
            "30": "ສາມ\u200bສິບ",
            "31": "ສາມ\u200bສິບ\u200bເອັດ",
            "100": "ໜຶ່ງ\u200bຮ້ອຍ",
            "101": "ໜຶ່ງ\u200bຮ້ອຍ\u200bໜຶ່ງ",
            "1000": "ໜຶ່ງ\u200bພັນ",
            "1001": "ໜຶ່ງ\u200bພັນ\u200bໜຶ່ງ",
            "10000": "ໜຶ່ງ\u200bໝື່ນ",
            "100000": "ໜຶ່ງ\u200bແສນ",
            "1000000": "ໜຶ່ງ\u200bລ້ານ",
        }
        for source, expected in cases.items():
            with self.subTest(source=source):
                self.assertEqual(spellout_cardinal(source), expected)


if __name__ == "__main__":
    unittest.main()
