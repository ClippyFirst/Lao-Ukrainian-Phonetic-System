# Adversarial stress-test diagnosis — 2026-12-14

## Scope

Review of the Lao stress paragraph and the supplied IPA output. The observed output contains valid source-side distinctions in several ordinary syllables (e.g. aspirated onsets, long vowels, diphthongs and affricates), but also malformed-looking runs such as `kʰuːəŋʋmtktŋlhʋ???` and `aːdpnkʰʋmmɲkʰŋkʰd???`.

## Code-path findings

- `src/lao_ukrainian/parser.py` segments phrase-delimited input into complete syllables and retains unsupported code points. It rejects known ambiguous labialized-onset boundaries, unconsumed suffixes, missing codas for short vowels, malformed tone-mark order and multiple tone marks.
- `src/lao_ukrainian/core.py` withholds IPA when structural uncertainty is present, and routes all target rendering through typed IPA. An unmapped target sequence is explicitly marked `???`.
- `src/lao_ukrainian/phonology.py` derives tone from the registered onset class, live/dead status, vowel length and tone mark. It does not encode tone contours in the segment string itself; the typed result carries tone metadata separately.
- Existing tests already cover tone-rule resolution, long/short vowel contrasts, codas, mixed-script input, Unicode, ambiguous onset clusters and malformed tone marks.

## Disposition

- DONE_VERIFIED: typed IPA → Ukrainian boundary and conservative withholding for known structural uncertainty.
- PARTIAL: stress paragraph contains at least two suspicious IPA runs. Their exact source-unit alignment is not recoverable from the pasted flat IPA alone; no speculative repair is made.
- BLOCKED: establish whether the two runs originate in segmentation, phonology or output serialization by capturing per-syllable `surface`, parser warnings, typed IPA segments and target-adapter unsupported symbol for the same input. Acceptance: every source unit is either fully consumed into a valid typed IPA result or retained as an explicit unresolved unit; no arbitrary IPA concatenation.
- PARTIAL: tone metadata needs a per-syllable trace in the stress output to verify contour retention. Acceptance: every supported syllable exposes tone category, contour, matched rule ID and source provenance.

## Existing PR reconciliation

PR #145 (MekongPhon neural-first CLI) is 24 commits ahead but 423 commits behind current main and diverged from an old merge base. Its CI was successful on its own head, but it is not safe to merge wholesale. Main already contains the typed MekongPhon adapter; port only after reconciling the CLI contract against current main.

## Verification

No local test suite was executed in this connector-only pass. Existing mainline tests and CI are recorded in the repository's existing handoff; no new test result is claimed.
