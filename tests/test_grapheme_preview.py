import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from lao_ukrainian import analyze
from lao_ukrainian.cli import main


class GraphemePreviewTests(unittest.TestCase):
    def test_unconsumed_tail_is_not_guessed_as_a_coda(self):
        syllable = analyze("ກາລ").syllables[0]
        preview = syllable.grapheme_preview
        self.assertIsNone(syllable.phonemic_ipa)
        self.assertEqual(syllable.practical_ukrainian, "ка???")
        self.assertEqual(preview.ipa_preview, "kaː")
        self.assertEqual(preview.status, "PROVISIONAL")
        self.assertEqual(preview.unresolved_graphemes, ("ລ",))
        self.assertIsNone(preview.graphemes[-1].ipa_hint)
        self.assertIn("CONSONANT_POSITION_NOT_ESTABLISHED", preview.warnings)
        self.assertEqual(preview.phonetic_result.status, "PROVISIONAL")
        self.assertTrue(all(s.certainty == "PROVISIONAL" for s in preview.phonetic_result.segments))

    def test_long_unresolved_runs_are_bounded_to_three_markers(self):
        syllable = analyze("ພຣະຣາຊອານາຈັກຣ໌ລາວ").syllables
        rendered = "".join(unit.practical_ukrainian or "" for unit in syllable)
        import re
        self.assertTrue(all(run == "???" for run in re.findall(r"\?+", rendered)), rendered)
        self.assertTrue(any(unit.grapheme_preview and unit.grapheme_preview.ipa_preview for unit in syllable))

    def test_multiple_tone_marks_show_segmental_preview_without_tone(self):
        syllable = analyze("ຂ່້າ").syllables[0]
        self.assertIsNone(syllable.phonemic_ipa)
        self.assertEqual(syllable.grapheme_preview.ipa_preview, "kʰaː")
        self.assertIn("TONE_NOT_INFERRED_BY_GRAPHEME_PREVIEW", syllable.grapheme_preview.warnings)
        self.assertIsNone(syllable.grapheme_preview.phonetic_result.tone_category)
        self.assertEqual(syllable.practical_ukrainian, "к'а")

    def test_unattached_preposed_vowel_is_not_guessed_without_an_onset(self):
        preview = analyze("ຂເ").syllables[0].grapheme_preview
        self.assertEqual(preview.ipa_preview, "kʰ")
        self.assertEqual(preview.unresolved_graphemes, ("ເ",))
        self.assertIsNone(preview.graphemes[-1].ipa_hint)
        self.assertEqual(preview.graphemes[0].role, "syllable-onset")
        self.assertIn("VOWEL_VALUE_CONTEXT_DEPENDENT", preview.warnings)

    def test_non_core_pali_onset_does_not_license_a_vowel_guess(self):
        syllable = analyze("ຆາ").syllables[0]
        preview = syllable.grapheme_preview
        self.assertIsNone(preview.ipa_preview)
        self.assertEqual(preview.status, "UNRESOLVED")
        self.assertEqual(preview.unresolved_graphemes, ("ຆ", "າ"))
        self.assertTrue(all(item.ipa_hint is None for item in preview.graphemes))
        self.assertIn("NO_CONFIDENT_SEGMENTAL_HINT", preview.warnings)
        self.assertIn("???", syllable.practical_ukrainian)

    def test_complete_syllable_does_not_receive_fallback_preview(self):
        self.assertIsNone(analyze("ຂາ").syllables[0].grapheme_preview)

    def test_text_cli_displays_provisional_preview_separately(self):
        output = StringIO()
        with patch("sys.argv", ["lao-ua", "ກາລ", "--engine", "rules"]), redirect_stdout(output):
            main()
        rendered = output.getvalue()
        self.assertIn("IPA=None", rendered)
        self.assertIn("IPA preview=kaː [PROVISIONAL]", rendered)
        self.assertIn("unresolved=ລ", rendered)
        self.assertIn("Confidence=LOW", rendered)


if __name__ == "__main__":
    unittest.main()
