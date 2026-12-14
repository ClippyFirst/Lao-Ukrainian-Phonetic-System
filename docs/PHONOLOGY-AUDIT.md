# Lao phonetic/transcription audit

## Scope

This audit targets failure modes that can produce a plausible-looking but wrong Ukrainian reading:

1. tone-class confusion;
2. silent high-class ຫ digraphs;
3. atomic ligatures ໜ / ໝ;
4. the dual role of ວ;
5. medial ອ as /ɔː/;
6. the restricted inventory of final consonants;
7. modern ຣ;
8. Ukrainian practical mapping of Lao /h/.
9. standalone ຽ and syllable-boundary preservation.

The project remains Vientiane-oriented. Lao tone values vary by dialect, and sources disagree on whether Vientiane should be analysed as five or six phonological tones. The system therefore exposes the tone rule used rather than pretending that one contour is universal.

## Findings and repairs

### 1. Inherent tone rules

The previous rule set incorrectly assigned the same unmarked live tone to middle- and high-class consonants and used an overly simplified dead-syllable matrix.

The revised rules follow the Vientiane-oriented teaching chart used by Northern Illinois University's Lao materials:

- high class + live → low-rising;
- middle class + live → low-rising;
- low class + live → high-rising;
- high/middle + dead short → high-rising;
- low + dead short → high-mid;
- high/middle + dead long → low-falling;
- low + dead long → high-falling;
- mai ek → high-mid;
- mai tho → low-falling for high class, high-falling for middle/low class;
- mai ti and mai catawa are restricted to the relevant middle-class pattern.

These are Vientiane-oriented phonological rules, not universal rules for every Lao variety.

### 2. Silent high-class digraphs

Forms such as ຫງ, ຫຍ, ຫນ, ຫມ, ຫລ/ຫຼ, and ຫວ contain a silent ຫ. It changes the tone class but does not add /h/ to the pronunciation.

Therefore:

- ຫນ... → /n.../, not /hn.../;
- ໜ... → /n.../;
- ຫມ... / ໝ... → /m.../;
- ຫຍ... → /ɲ.../;
- ຫງ... → /ŋ.../;
- ຫລ... / ຫຼ... → /l.../;
- ຫວ... → /ʋ.../.

### 3. ວ is not only /w/

Initial ວ is represented here as /ʋ/ with Ukrainian practical output в. Final ວ is /w/. In closed syllables, standalone ວ can also be part of the vowel /uːə/.

The engine now distinguishes initial /ʋ/, final /w/, the closed /uːə/ spelling, and the corresponding open spelling.

### 4. Medial ອ

ອ is normally a silent vowel carrier in onset position, but after another consonant it can represent long /ɔː/.

Examples used in adversarial tests include ອາ → /aː/, ອໍ → /ɔː/, ຈອກ → /tɕɔːk/, and ຫນອງ → /nɔːŋ/.

### 5. Final consonants

The final inventory was too permissive. Modern Lao does not use arbitrary consonant letters as codas.

The canonical registry now limits final consonants to the attested set: /p/ ບ, /t/ ດ, /k/ ກ, /m/ ມ, /n/ ນ, /ŋ/ ງ, /w/ ວ, /j/ ຍ, and /n/ ຣ in the loan/extended spelling context.

This prevents consonants such as ສ or ລ from being silently accepted as normal finals.

### 6. Modern ຣ

Modern Lao does not have a stable native /r/ reading for ຣ. It is associated with loans, historical spelling, and variant usage; /l/ is documented for modern Lao readings.

The system therefore uses /l/ as the default phonological value but marks ຣ as analysis-dependent, leaving /r/ available for explicitly foreign/historical cases.

### 7. Ukrainian practical output for /h/

The project policy maps Lao /h/ to Ukrainian г, rather than х. This is a phonetic/practical-transcription decision, not a claim that Ukrainian has a perfect one-to-one phoneme equivalent.

## Adversarial regression set

The regression suite now explicitly checks:

- ຂາ — high-class live syllable;
- ກາ — middle-class live syllable;
- ຄາ — low-class live syllable;
- ກ່າ, ກ້າ, ຄ້າ — tone-mark contrasts;
- ກັບ — checked short syllable with stop coda;
- ດວງ — closed /uːə/ spelling;
- ກວາງ — open /uːə/ spelling;
- ຫນອງ — silent high-class digraph;
- ໜາ — atomic high-class ligature;
- ຣະ — analysis-dependent modern ຣ;
- ຫາ — /h/ → Ukrainian г;
- carrier and invalid mixed-script cases.

## Source basis

The orthographic/phonological audit was checked against Richard Ishida's Lao orthography notes and character database, Northern Illinois University's SEAsite Lao teaching materials and Vientiane tone charts, and Lao phonology summaries documenting dialectal variation.

The implementation intentionally separates source evidence, IPA analysis, and Ukrainian practical-transcription policy so that a policy choice cannot masquerade as a Lao phonological fact.


### 8. Standalone ຽ and syllable boundaries

The vowel sign ຽ can occur without the preposed ເ in forms such as ວຽງ. The browser parser recognizes this structure as /iːə/ and parses ວຽງ as one syllable. Segmentation also rejects a postposed vowel sign as if it were a valid prefix before a later onset, and penalizes a false coda boundary when the following character is a vowel sign attached to the next onset. These are orthographic heuristics, not a substitute for lexical analysis.

## Adversarial IPA-preview correction — 2026-12-14

- Starting `main`: `888752941eec01ae10939c7bcd3d2ed372eac23c`. Dedicated branch: `fix/lao-position-aware-ipa-preview-20261214`; draft PR [#288](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/288). Exact branch head: `b9575a9060a9aaa6492c1cdb887d545ea063c17d`.
- Reproduced a concrete preview defect from the adversarial text: when structural parsing left graphemes unassigned, the fallback mapped every remaining consonant to its initial IPA and every remaining vowel sign to a context-free IPA value. This could concatenate unrelated hints into invalid-looking strings (e.g. the observed `ʋmtktŋlhʋ` run).
- Fix: only structurally assigned onset, vowel and coda components can contribute to the provisional IPA preview. Unassigned consonants remain unresolved-position graphemes; unattached vowel signs remain unresolved context-dependent components. They are retained in the typed preview and rendered as uncertainty, not guessed IPA.
- Regression coverage: `tests/test_grapheme_preview.py` and `tests/test_core.py`, including unresolved tails, unattached preposed vowels, unknown Pali onset and typed-segment counts.
- Exact-head Verify [49298208230 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49298208230): 368 Python tests, 205 browser-engine tests, 30 Chromium UI tests; IPA-gold schema, repository/evidence audit, external-G2P harness, build, generated-data reproducibility and built-page checks all passed. MekongPhon deterministic rule-profile benchmark [49298208092 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49298208092).
- Status: preview-position integrity DONE_VERIFIED on the exact PR head. Broad contextual tone coverage, source-role derivation and lexical word segmentation remain PARTIAL / evidence-limited; no tone or lexical pronunciation was invented.


## Final merge verification — 2026-12-14

- Fix merged by PR [#288](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/288); code merge commit: `a8b19ea3660246d4365071ea16979b58a5a8c771`.
- Post-merge `verify` [49301168561](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49301168561) passed: 368 Python tests, 205 browser-engine tests and 30 Chromium UI tests.
- Post-merge MekongPhon deterministic rule-profile [49301168604](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49301168604), three-engine benchmark [49301168683](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49301168683), Hybrid v2 HVULao 1k stress [49301168570](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49301168570) and HVULao three-engine stress [49301168580](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49301168580) all passed.
- Final status: position-aware IPA preview integrity DONE_VERIFIED. Broader tone coverage and lexical word segmentation remain PARTIAL / evidence-limited; the fallback does not fabricate IPA for unresolved positions.


## Live main reconciliation — 2026-12-14 20:31 UTC+2

- Verified default branch \`main\` at \`cb07467a88a0a5d008347965722ef25363a999a0\`. Exact push workflow [49304049960](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49304049960) completed successfully. No local tests are claimed in this connector-only pass.
- Current open architectural PR: [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145). Its neural-first CLI/Python typed-IPA stage is not in current main. Head \`a70769d7005e40e15b68a3df181cadbfa4cce51f\` is 24 commits ahead / 428 behind current main, merge base \`c0d7218da907dbe0bae6cadb42824ca0cd09b83a\`, and GitHub reports non-mergeable. It remains open because its core change is unique; do not merge wholesale or force-update. Acceptance: selective port onto a fresh current-main branch, exact-head Python/Node/Chromium + pinned model smoke/benchmark + generated-data checks, then verify Pages architecture separately.
- The neural-first PR's historic exact-head CI does not establish current-main integration. The static Pages app still cannot run the Python/PyTorch model without a separately deployed inference backend. Independent adjudicated Lao IPA gold remains 0; tone/contextual and word-segmentation coverage remain PARTIAL / evidence-limited.
- \`main\` branch protection was reported disabled by GitHub; no repository settings were changed. Preserve this as a release-control risk.
