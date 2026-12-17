import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from types import SimpleNamespace
from unittest.mock import patch

from lao_ukrainian.cli import main


def neural_result(ukrainian=None):
    values = {
        "input": "ຂາ",
        "model_id": "byumatrixlab/lao-ipa-tonal",
        "model_revision": "e02608cfcb18abfe6b1916f5f4774bfac9ac788d",
        "raw_ipa": "kʰaː˩˥",
        "status": "OK",
        "warnings": (),
        "to_dict": lambda: {"raw_ipa": "kʰaː˩˥"},
    }
    if ukrainian is not None:
        values["ukrainian"] = ukrainian
    return SimpleNamespace(**values)


class MekongPhonCliTests(unittest.TestCase):
    def test_explicit_neural_engine_stops_after_ipa_by_default(self):
        result = neural_result()
        output = StringIO()
        with patch.object(sys, "argv", ["lao-ua", "ຂາ", "--engine", "mekongphon-tonal"]), \
             patch("lao_ukrainian.mekongphon.transcribe_ipa", return_value=result) as ipa, \
             patch("lao_ukrainian.mekongphon.transcribe_lao") as target, \
             redirect_stdout(output):
            main()
        ipa.assert_called_once_with("ຂາ", tonal=True, revision=None, device="auto", num_beams=5)
        target.assert_not_called()
        self.assertIn("IPA: kʰaː˩˥", output.getvalue())
        self.assertIn("IPA status: OK", output.getvalue())
        self.assertNotIn("Ukrainian:", output.getvalue())

    def test_target_adaptation_is_explicit_second_stage(self):
        result = neural_result("к'а")
        output = StringIO()
        with patch.object(sys, "argv", ["lao-ua", "ຂາ", "--engine", "mekongphon-tonal", "--to-ukrainian"]), \
             patch("lao_ukrainian.mekongphon.transcribe_ipa") as ipa, \
             patch("lao_ukrainian.mekongphon.transcribe_lao", return_value=result) as target, \
             redirect_stdout(output):
            main()
        ipa.assert_not_called()
        target.assert_called_once_with("ຂາ", tonal=True, revision=None, device="auto", num_beams=5)
        self.assertIn("Ukrainian: к'а [OK]", output.getvalue())

    def test_non_tonal_engine_uses_the_same_two_stage_contract(self):
        result = neural_result()
        with patch.object(sys, "argv", ["lao-ua", "ຂາ", "--engine", "mekongphon-nontonal"]), \
             patch("lao_ukrainian.mekongphon.transcribe_ipa", return_value=result) as ipa, \
             patch("lao_ukrainian.mekongphon.transcribe_lao") as target, \
             redirect_stdout(StringIO()):
            main()
        ipa.assert_called_once_with("ຂາ", tonal=False, revision=None, device="auto", num_beams=5)
        target.assert_not_called()

    def test_default_engine_uses_mekongphon_tonal_ipa_stage(self):
        output = StringIO()
        with patch.object(sys, "argv", ["lao-ua", "ຂາ"]), \
             patch("lao_ukrainian.cli.analyze", side_effect=AssertionError("default must not select grapheme rules")), \
             patch("lao_ukrainian.mekongphon.transcribe_ipa", return_value=neural_result()) as ipa, \
             patch("lao_ukrainian.mekongphon.transcribe_lao") as target, \
             redirect_stdout(output):
            main()
        ipa.assert_called_once_with("ຂາ", tonal=True, revision=None, device="auto", num_beams=5)
        target.assert_not_called()
        self.assertIn("IPA: kʰaː˩˥", output.getvalue())
        self.assertNotIn("Ukrainian:", output.getvalue())

    def test_missing_neural_dependencies_never_fall_back_to_rules(self):
        with patch.object(sys, "argv", ["lao-ua", "ຂາ", "--engine", "mekongphon-tonal"]), \
             patch("lao_ukrainian.mekongphon.transcribe_ipa",
                   side_effect=RuntimeError("Install optional neural dependencies")) as ipa, \
             patch("lao_ukrainian.cli.analyze",
                   side_effect=AssertionError("silent fallback is forbidden")):
            with self.assertRaisesRegex(RuntimeError, "optional neural dependencies"):
                main()
        ipa.assert_called_once()


    def test_to_ukrainian_flag_is_rejected_for_non_mekongphon_engines(self):
        for engine in ("rules", "hybrid-v2", "meta-hybrid-v3"):
            with self.subTest(engine=engine), patch.object(
                sys, "argv", ["lao-ua", "ຂາ", "--engine", engine, "--to-ukrainian"]
            ):
                with self.assertRaises(SystemExit) as raised:
                    main()
                self.assertEqual(raised.exception.code, 2)


if __name__ == "__main__":
    unittest.main()

