import unittest

from lao_ukrainian.numeric import spellout_cardinal, NumericContextRequired


class TestNumericSpellout(unittest.TestCase):
    def test_native_and_ascii_digits_share_cardinal_rules(self):
        self.assertEqual(spellout_cardinal("໑໑"), "ສິບ\u200bເອັດ")
        self.assertEqual(spellout_cardinal("11"), "ສິບ\u200bເອັດ")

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


if __name__ == "__main__":
    unittest.main()
