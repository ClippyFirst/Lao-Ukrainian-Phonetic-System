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


## Comprehensive phonetic IPA coverage expansion — 2026-12-15

**Scope:** Vientiane-oriented Lao profile first; dialects remain separate. This is an evidence-gated coverage update, not a claim of complete IPA coverage.

### Newly consolidated source evidence

- Ueda's Vientiane description is a one-speaker phonological baseline, not a population norm. It supports a 20-onset inventory, nine vowel qualities with short/long contrast, three diphthongs, nine codas and five lexical tones, with tone availability conditioned by live/checked rhyme type. The paper's extracted vowel/diphthong symbols contain text corruption in some locations; those forms must be checked against the original publication before any machine-readable IPA is added. [Ued94]
- Ueda reports candidate narrow-phonetic behaviours requiring source-located, environment-specific validation: possible affrication of /c/; preglottalized or implosive-like realizations of /b,d/; retracted /s/ before front vowels; vowel nasalization after /h/; variable approximant/fricative/vocalic realizations of /w/; reduced frication of /j/ before wide vowels; and unreleased stop codas. These are not new phonemes and must not be applied as universal replacements. [Ued94]
- Yanagimura measured all 25 ordered combinations of the five Vientiane tones. Carryover effects are stronger/longer and tend toward assimilation of following onset F0; anticipatory effects are mostly dissimilatory. This is a contextual F0 layer, not 25 additional lexical tones. [Yan11]
- Lao word/foot structure includes stressed tone-bearing syllables, dependent unstressed syllables, clitics, and final-foot prominence; loanword and compound syllables can reduce or neutralize tone. The existing tone function accepts onset class, syllable type, vowel length and tone mark, but no preceding/following tone or prosodic-position context. [Enf07, Enf20]

### Verified implementation comparison

- `src/lao_ukrainian/phonology.py` currently computes a lexical tone category from local onset/rhyme/tone-mark features and applies the selected IPA profile. It does not model the 25 adjacent-tone F0 contexts, stress/foot structure, phrase position, or the reported segmental phonetic variants.
- Existing fixtures and tone rules remain valuable lexical-tone coverage; they are not evidence that contextual surface F0 or narrow allophones are implemented.
- Open PR [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145) remains unique for its neural-first typed-IPA Python/CLI stage but is 24 ahead / 428 behind current main and non-mergeable. Do not merge wholesale. Selective port is a separate engineering task after this profile/evidence contract is implemented and reviewed.

### Task ledger

| Work item | Status | Acceptance evidence |
|---|---|---|
| Lexical inventory and live/checked tone conditioning | PARTIAL | Existing source-backed registries/tests; complete inventory and profile limits still require independent review |
| All 25 adjacent-tone contexts | TODO | 25 context fixtures with source-located measured trajectories, tone-pair order, prosodic position and independent acoustic checks; no guessed curves |
| Stress, foot, clitic and minor-syllable handling | PARTIAL | Profile-specific segmentation and prosodic evidence plus positive/negative fixtures and Python/browser parity |
| Reported onset/coda allophones | TODO | Each rule must include exact environment, source locator, profile, competing variants, and independent native-speaker/audio adjudication before runtime promotion |
| Independent Vientiane broad/narrow IPA gold | BLOCKED | No complete independently adjudicated, speaker-balanced gold set is established; current independent gold count remains 0 |
| PR #145 neural-first integration | BLOCKED / separate | Selective port to current main; exact-head Python/Node/Chromium, pinned-model and build verification; separate Pages inference architecture decision |

### Implementation policy

Keep three separate outputs: (1) phonemic IPA for lexical contrasts; (2) profile-conditioned broad phonetic IPA for systematic, source-supported allophones; (3) narrow token transcription only when the audio is available. Preserve lexical tone labels separately from contextual F0 tracks. Do not infer stress, speech rate, phrase position, or an individual speaker's tone trajectory from spelling alone. Do not copy the corrupted vowel symbols or turn auditory observations from one speaker into universal deterministic rules.

**Next acceptance batch:** inspect original Ueda figures/tables and Yanagimura's acoustic methods/results; derive a 25-pair context inventory without inventing numeric contours; audit Enfield foot/clitic structures against current segmentation; then collect independently annotated Vientiane audio before implementing narrow rules.


### Full-text verification addendum — Ueda (1994)

The full-text extraction was checked against exact printed/PDF page locators. It strengthens several testable distinctions while reinforcing the OCR limitation:

- Inventory locators: 20 onsets (§2.1, printed p.97 / PDF p.3); nine vowel qualities and three diphthongs (§3.1.1, printed pp.101–102 / PDF pp.7–8); nine codas (§3.2, printed pp.103–104 / PDF pp.9–10); five basic tone categories (§4.2, printed pp.106–108 / PDF pp.12–14). The parsed vowel chart has multiple damaged symbols, so only unambiguous symbols may be carried forward.
- The paper's own five-level tone values are [24], [34], [33], [21], [52]. It reports that the first rising category may surface [22] or [23] when another syllable follows without a break, while isolated monosyllables tend to show [24]. This is a weakly maintained, speaker-/word-variable distinction, not a justified sixth lexical tone. (§4.1–4.3, printed pp.106–110 / PDF pp.12–16.)
- Long checked syllables permit the low-falling and full-falling tones; short checked syllables permit high-rising and mid-level tones. Open syllables show the five basic categories. Preserve this rhyme-class restriction in broad phonological IPA.
- Explicitly conditioned onset observations include /s/ → [S] before the source's /i, ii/; /y/ → [j] with friction often lost before /a, aa/; /h/ nasalizing the following vowel; and /w/ varying [w] ~ [v] ~ [u]. /p,t,c,k/ are described as fortis; aspirated /ph,th,kh/ as lenis, with occasional weak friction on /kh/. The source's preglottalized/implosive-like /b,d/ variants include OCR-damaged symbols; do not normalize these to a specific IPA segment without inspecting the original scan. (§2.2, printed pp.97–100 / PDF pp.3–6.)
- Stop codas /-p,-t,-k,-ʔ/ are explicitly unreleased. Sonorant codas include nasals and glides; retain the source's velar nasal symbol as OCR-uncertain until scan verification. (§3.2, printed pp.103–104 / PDF pp.9–10.)
- The paper reports an unstressed non-final light CV syllable with short /a/ and neutral [33], chiefly in some polysyllabic words; question particles can show [34] sentence-finally versus [33] in ordinary use; tones are smoothed medially and preserved/exaggerated on final independent words. (§5–6, printed pp.112–113 / PDF pp.18–19.)

**Yanagimura limitation:** Undermind could not retrieve the Yanagimura PDF in this pass. The all-25-pairs result is retained as a bibliographic/report-level finding only; no pairwise numerical trajectories, durations or effect sizes are added. Acceptance requires inspection of the original article or audio/measurement data.


## Owner scope decision and exact-head numeric continuation — 2026-12-15

- **User-directed scope:** independent IPA gold collection, audio submission, outside adjudication and independent-expert review are explicitly **DEFERRED / OUT OF SCOPE** for this continuation. They are not current execution blockers and no request for those materials is outstanding. Do not acquire, annotate or claim independent gold. Existing counts/accuracy statements remain historical factual disclosures only; no accuracy claim is introduced.
- **Work retained in scope:** continue using already registered, rights-checked public sources and existing code/tests to improve deterministic orthographic structure, source-phonology rules, typed IPA boundaries, Ukrainian IPA adaptation, numeric preprocessing, Python/browser parity, and fail-closed handling. Only add IPA values where existing source evidence gives an exact, applicable environment; unsupported combinations stay explicit.
- **Numeric continuation branch:** `feat/cldr-numeric-spellout-ipa-2026-12-15`, PR #293, exact head `76bc20ee50544488df9fbf86759d7e32aecf3448`. The latest exact-head workflows are all complete: Verify #4981 (run 49537992799) SUCCESS; MekongPhon benchmark #287 (run 49537992664) SUCCESS.
- **Verified fixes on this head:** protected numeric-leading hyphenated identifiers and spaced date/range separators from accidental cardinal expansion; Khmer structural segmentation benchmarks can disable pronunciation-number expansion so their source-reconstruction contract remains orthographic. Regression tests are included in the branch.
- **Numeric acceptance status:** cardinal spellout and the tested protected contexts are implemented; explicit date/time/year/currency/percentage/ordinal/phone reading modes remain TODO rather than being guessed. Python source spans are Unicode code-point offsets; browser source spans are UTF-16 code-unit offsets and carry an explicit unit label. This runtime-specific contract remains documented; no false parity claim is made.
- **Remaining phonological work:** existing profile-specific structural/context matrices remain PARTIAL/TODO and should be advanced from already available source-located evidence. Do not promote dictionary/model agreement, CLDR spellout, or parser coverage into pronunciation evidence. Preserve unresolved/provisional statuses and source provenance.
- **Local verification:** not run in this connector-only environment (the prior local clone attempt failed because github.com DNS was unavailable). Hosted exact-head CI above is the verification evidence; it does not replace unrun local commands or establish linguistic accuracy.


## Owner-directed scope correction — 2026-12-15

This section supersedes the earlier gold-corpus status and any next-step wording that treated independent audio adjudication as a current prerequisite.

| Work item | Current status | In-scope acceptance |
|---|---|---|
| Independent Vientiane broad/narrow IPA gold | **DEFERRED / OUT OF SCOPE** | No audio collection, annotator recruitment or independent adjudication in this continuation. Do not report its absence as a blocker. |
| Lexical inventory and live/checked tone conditioning | PARTIAL | Extend only from already registered, rights-checked source claims and existing deterministic tests; preserve dialect/profile scope. |
| 25 ordered adjacent-tone contexts | TODO / evidence-limited | Keep the lexical five-tone inventory distinct from surface F0. Add a contextual schema or deterministic behavior only where the cited source supplies exact, applicable values; do not fabricate trajectories. |
| Stress, foot, clitic and minor-syllable handling | PARTIAL | Continue orthographic/structural parsing and regression coverage supported by existing sources; unsupported prosodic realization remains typed unresolved. |
| Reported onset/coda allophones | TODO / evidence-limited | Implement only exact, source-located environments already established in the cited literature. Do not generalize single-speaker observations or invent narrow variants. |
| PR #145 neural-first integration | BLOCKED / separate architecture task | Keep its existing integration and Pages constraints separate from phonological coverage; no wholesale merge. |

**Current execution focus:** complete deterministic structural and lexical-rule tests using the existing Vientiane profile and registered sources; preserve phonemic tone labels separately from contextual F0 and narrow phonetics. No audio acquisition or independent IPA gold is part of the acceptance gate.


## Numeric preprocessing and verification addendum — 2026-12-15

**DONE_VERIFIED:** CLDR Lao cardinal spellout is integrated before the existing phonological/typed-IPA pipeline. PR [#295](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/295) merged as `4e979ea17acf73e3a16d507ed7a8a1887aecf8db`; PR [#296](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/296) fixed and tested repeated/mixed signs (merged `172dd47d423ab609d673be018bf52af069a34d29`). Main Verify [49581002404](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581002404) passed. A separate 1k text-domain stress benchmark failed before inference with GitHub API HTTP 403 rate limiting [49581002602](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581002602); PR [#297](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/297) adds read-only workflow-token authentication and is merged as `cefcfc2e7cea8b6194efb9f392acb694987db6c4`. Post-fix exact-main stress rerun [49581893184](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893184) remains IN PROGRESS. This is orthographic number expansion, not IPA gold or pronunciation-accuracy evidence. Independent IPA gold remains DEFERRED / OUT OF SCOPE.


## HVULao 1k stress rerun — 2026-12-15

**DONE_VERIFIED (engineering stress only):** the authenticated rerun [#49581893184](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893184) passed on main commit `cefcfc2e7cea8b6194efb9f392acb694987db6c4`; artifact [#16902410909](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893184/artifacts/16902410909), SHA-256 `fd7e8854bdc32f998e9f22e1eb39e1b5c6f32b6c3bd79473f84abc074c4cdd09`. Hybrid rendering was 1,000/1,000; complete IPA sentence coverage 661/1,000; neural coverage 934/1,000; zero runtime errors. This dataset has no IPA gold, so the run does not measure pronunciation accuracy. The preceding 403 was an unauthenticated GitHub API rate limit before data load, fixed by PR #297 using a read-only workflow token.


## Hybrid v2 tone-association rerun — 2026-12-15

**DONE_VERIFIED (engineering parseability only):** exact-main Hybrid v2 rerun [#49581893348](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893348) passed; artifact [#16902301053](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893348/artifacts/16902301053), JSON SHA-256 `449f87bf60b63f3e5b41b83c050045862b656aab95e1cbb2c556aa6397146554`. It produced 228/1,000 parseable tonal IPA rows (22.8%), 10 fully order-aligned tone rows and 4 partial rows; 920 rows remain unaligned. Neural tone predictions cover only 200/18,042 phonetic units (1.109%) and remain UNCERTAIN. This supports keeping per-syllable tone association PARTIAL; it does not establish contour accuracy or justify filling missing tone contexts. The corpus has no IPA gold.


## Current phonology audit reconciliation — 2026-12-16

- Current `main`: `7d51fc10a7f3c6b15f998fcafdcacde4268a9bd5`; exact-main Verify [49838931169 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49838931169). Documentation continuation PR [#324](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/324) exact-head Verify [49892682626 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49892682626).
- Bounded source evidence now integrated: Yanagimura (2011) 25 ordered adjacent-tone pairs; Cole (2016) four lexical tone/quantity probes; Ueda (1994) nine lexical tone/rhyme probes. These support source-indexed evidence only. They do not constitute balanced lexical coverage or a deterministic connected-speech contour predictor.
- Current classifications: contextual 25-pair register DONE_VERIFIED; lexical tone × rhyme coverage PARTIAL; surface-contour prediction PARTIAL; Ukrainian labialized-onset adaptation PARTIAL / specialist review required; independent IPA gold DEFERRED / OUT OF SCOPE; automatic orthographic source-role derivation PARTIAL/BLOCKED where evidence is missing.
- PR #145 remains open and intentionally untouched because its neural-first CLI default conflicts with the adopted deterministic-default contract. No runtime phonological rule, IPA gold row or Ukrainian labialization mapping was introduced by this documentation continuation.


## Additional Vientiane Lao evidence search — 2026-12-16

The new targeted literature search did not identify an additional rights-cleared, source-located Vientiane lexical/acoustic dataset. Ueda's full-text rhyme-class distributions (live: five tones; long checked: two falling tones; short checked: high-rising and high-mid) are already represented in `data/lao/tone_rhyme_evidence.json`; they are one-informant source analysis, not a balanced lexical inventory. Yanagimura's 25-pair study uses one long-open nonce /maalaa/ template and aggregate F0, not lexical rime/token-level contours. Enfield's Lao conversation corpus does not establish Vientiane provenance or acoustic tone alignment. MekongPhon reports a large Lao orthography–IPA corpus, but dialect, source audio, tone/length convention and exact license are not established in the available description. No new runtime tone, lexical IPA or Ukrainian mapping is justified.

Current acceptance remains PARTIAL: lexical tone × vowel × quantity × coda coverage, speaker-linked contextual contours, connected-speech/focus/particle intonation, and rights-cleared Vientiane audio. The neural-first CLI PR #145 remains untouched under the existing deterministic-default decision.


## Additional Vientiane Lao evidence search — 2026-12-16

The new targeted literature search did not identify an additional rights-cleared, source-located Vientiane lexical/acoustic dataset. Ueda's full-text rhyme-class distributions (live: five tones; long checked: two falling tones; short checked: high-rising and high-mid) are already represented in `data/lao/tone_rhyme_evidence.json`; they are one-informant source analysis, not a balanced lexical inventory. Yanagimura's 25-pair study uses one long-open nonce /maalaa/ template and aggregate F0, not lexical rime/token-level contours. Enfield's Lao conversation corpus does not establish Vientiane provenance or acoustic tone alignment. MekongPhon reports a large Lao orthography–IPA corpus, but dialect, source audio, tone/length convention and exact license are not established in the available description. No new runtime tone, lexical IPA or Ukrainian mapping is justified.

Current acceptance remains PARTIAL: lexical tone × vowel × quantity × coda coverage, speaker-linked contextual contours, connected-speech/focus/particle intonation, and rights-cleared Vientiane audio. PR #145 remains open and untouched under the existing deterministic-default decision.
