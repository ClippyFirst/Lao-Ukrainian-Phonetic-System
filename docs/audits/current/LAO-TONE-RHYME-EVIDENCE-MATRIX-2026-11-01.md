# Lao tone–rhyme evidence matrix — 2026-11-01

**Profile:** central/Vientiane Lao only. This is a source-derived research matrix, not an IPA gold set or a production specification.

## Source baseline

| Dimension | Source-reported result | Status | Locator |
|---|---|---|---|
| Syllable decomposition | consonant + rhyme + tone; rhyme = vowel + final consonant | SOURCE_REPORTED | Ueda (1994), abstract; pp. 95–115 |
| Onset inventory | 20 consonants | SOURCE_REPORTED | Ueda (1994), abstract |
| Monophthongs | 9 vowel qualities | SOURCE_REPORTED | Ueda (1994), abstract |
| Diphthongs | 3 categories; the middle symbol in the abstract's OCR needs PDF confirmation | SOURCE_REPORTED / TRANSCRIPTION_CHECK | Ueda (1994), abstract |
| Vowel length | each vowel has a phonemic short/long contrast | SOURCE_REPORTED | Ueda (1994), abstract |
| Codas | /p, t, k, ʔ, m, n, ŋ, w, j/ | SOURCE_REPORTED | Ueda (1994), abstract |
| Lexical tones | low-rising, high-rising, high-mid level, low-falling, high-falling | SOURCE_REPORTED | Ueda (1994), abstract |
| Tone variation | non-phonemic variation occurs within the low-rising category | SOURCE_REPORTED | Ueda (1994), abstract |
| Exceptional unstressed syllable | non-final polysyllabic /a/ may have no coda and neutral tone | SOURCE_REPORTED | Ueda (1994), abstract |

Primary reference: Reiko Ueda (1994), “The Phonology of the Vientiane Dialect of Lao,” Gengo Kenkyu 106:95–115, [J-STAGE record and DOI](https://doi.org/10.11435/gengo1939.1994.106_95).

## Contextual tone realization: Yanagimura's controlled bitonal study

Yanagimura (2011), *Contextual Tonal Variations in Vientiane Lao*, Journal of Mekong Societies 7(1), 1–16, studies all 25 ordered combinations of the five lexical tones. The stimuli are nonce /maalaa/ sequences: two long open /aa/ rhymes with /m/ and /l/ onsets, placed in a carrier sentence. Four native speakers, all born and raised in Vientiane (three women, one man), produced the materials. The study reports 600 recorded utterances and 568 analyzed after excluding incorrect or creaky-voice productions. F0 was measured in Praat; the analysis samples seven positions across the following/preceding syllable.

| Finding | Reported result | Permitted inference |
|---|---|---|
| Carryover | Preceding-tone effects are significant at all seven measured positions; pooled F0 differences are 51 Hz at following-syllable onset, 29 Hz at vowel onset, 11 Hz at vowel midpoint and 4 Hz at vowel offset | A preceding tone can measurably shift the following tone's surface F0; the effect decays over the syllable |
| Carryover direction | Generally assimilatory to the preceding tone's offset; Tone 3 and Tone 4 have relatively high offsets, Tone 2 and Tone 5 low offsets, Tone 1 intermediate | Contextual F0 must not be equated with a changed lexical tone category |
| Anticipatory | Pooled F0 difference attributed to following tone is no more than 4 Hz at any reported position | Smaller than carryover in this experiment |
| Anticipatory direction | Mostly dissimilatory; the following tone's F0 contour can lower or raise portions of the preceding tone depending on the following contour | Do not model context as a single uniform carryover shift |

**Scope limit:** these 25 combinations are tonal-context combinations, not 25 lexical tone × rhyme cells. All stimuli use the same long-open /aa/ segmental template; the study does not test stop, glottal, nasal or glide codas, vowel-quality interactions, short/long contrasts, lexical items or a broad speaker population. It supplies aggregate acoustic evidence, not raw speaker-level contours or a deterministic rule for selecting a surface contour. It therefore strengthens the connected-speech evidence but does not close the lexical tone × rhyme matrix or justify changing runtime tone output.

The article's numerical contour labels (e.g. Tone 3 [451], Tone 5 [215]) are retained as this study's own notation. Do not mechanically equate those labels with Ueda's [24], [34], [33], [21], [52] transcription; the project keeps the source analyses distinct unless a source-grounded crosswalk is established.

## Tone × rhyme matrix: established and missing cells

| Rhyme dimension | Current evidence | Matrix state | Required next evidence |
|---|---|---|---|
| Short vs long vowel | Contrastive in Ueda's Vientiane analysis | ESTABLISHED_AT_INVENTORY_LEVEL | Exact vowel × coda × tone cells |
| Stop coda /p,t,k/ | All occur in the coda inventory | NOT_ESTABLISHED_BY_TONE | Tone distribution by stop and vowel length |
| Glottal coda /ʔ/ | Included in coda inventory | NOT_ESTABLISHED_BY_TONE | Restrictions and acoustic realization by rhyme |
| Nasal coda /m,n,ŋ/ | Included in coda inventory | NOT_ESTABLISHED_BY_TONE | Tone × nasal place × vowel length |
| Glide coda /w,j/ | Included in coda inventory | NOT_ESTABLISHED_BY_TONE | Offglide realization and tone interaction |
| Three diphthongs | Inventory-level evidence exists | PARTIAL | PDF confirmation, phonetic trajectories and coda compatibility |
| Five tone categories | Category inventory established for central Vientiane | ESTABLISHED_AT_INVENTORY_LEVEL | Instrumental contours and lexical examples per rhyme |
| Low-rising variation | Explicitly non-phonemic in Ueda | PARTIAL | Preserve as phonetic variation, not extra lexical tone |

Do not infer tone-by-coda restrictions from Lao orthographic tone marks alone. Orthographic live/dead and consonant-class rules are not substitutes for lexical tone inventory or acoustic contour measurements.

## Labialized onsets and Ukrainian adaptation

Erickson (2001), [“On the Origins of Labialized Consonants in Lao”](https://sealang.net/sala/archives/pdf4/erickson2001origins.pdf), argues that labialized consonants pattern as unit phonemes rather than consonant–glide sequences. The paper reports restricted distribution, including absence before rounded vowels. Its six-tone discussion cites a different descriptive tradition; do not merge that account into Ueda's five-category central Vientiane profile without dialect reconciliation.

| Analysis | Ukrainian adapter status | Decision |
|---|---|---|
| /w/ or [w] | PARTIAL | Keep separate from Ukrainian /ʋ/ pending target-policy review |
| /kʷ/, /tʷ/, /sʷ/ as unit segments | BLOCKED | Do not automatically rewrite as consonant + /w/ |
| /kw/ or /kʰw/ as true sequences | EVIDENCE_LIMITED | Use only where a source/profile establishes sequence analysis |
| Ukrainian «кв» | NOT_ADJUDICATED | May imply two segments; no universal mapping approved |

## Acceptance items

1. Extract Ueda's full consonant, vowel, rhyme and tone tables with page-level locators.
2. Resolve the OCR/transcription of the middle diphthong from the PDF before encoding it.
3. Build a lexical probe table with profile, onset, vowel, length, coda, tone, phonetic contour and source locator.
4. Obtain consented central Vientiane audio with rights metadata and double-annotate phonemic and phonetic IPA.
5. Review labialized segments against both the selected Vientiane profile and Erickson before choosing Ukrainian spellings.

**Status:** PARTIAL. The inventory baseline is source-supported; tone × rhyme cells, acoustic contours and Ukrainian labialization policy remain unverified. Independent expert gold = 0. No IPA labels were created.


## Separate six-tone/rhyme analysis in Erickson (2001)

Erickson's §2.4 (pp. 137–138) adopts six tones from Hoshino & Marcus (1981) and Morev et al. (1979), rather than Ueda's five-tone central Vientiane inventory. In that adopted analysis:

| Syllable/rhyme type | Tone distribution reported by Erickson | Scope |
|---|---|---|
| Open syllable | all six tones | Erickson's reference framework |
| Glottal-stop coda /ʔ/ | short vowels only; two tones | Erickson's reference framework |
| Other stop codas | four tones | Erickson's reference framework |

This is valuable tone × rhyme evidence, but it is not evidence that central Vientiane has six tones. The two systems must be represented as distinct source analyses until dialect, informant and transcription conventions are reconciled. Erickson's synchronic unit-phoneme argument for labialized consonants (§3, pp. 138–139) is stronger than its tentative historical CuV → CʷV derivation (§5.1 and conclusion, pp. 142–143).


## 7. Full-text extraction from Ueda (1994): rhyme classes and tone distribution

The full J-STAGE PDF is now inspected. The study's field sample is one 46-year-old woman born and raised in Haysok, central Vientiane (p. 96, note 3). The paper describes a detailed speaker-specific system; it is not a multi-speaker population survey.

Ueda distinguishes two rhyme classes:

| Class | Definition | Members |
|---|---|---|
| 平韻 (plain rhyme) | open rhyme or sonorant/glide coda | no coda, /m,n,ŋ,j,w/ |
| 促韻 (checked rhyme) | stop/glottal coda | /p,t,k,ʔ/ |

The phonotactic restrictions are explicit: a short vowel normally requires a coda; only long vowels and diphthongs can form open syllables; front vowels do not occur with coda /j/; back vowels do not occur with coda /w/ (pp. 96, 104–105). This is more informative than treating all nine finals as one undifferentiated coda set.

### Five-tone base inventory and rhyme-conditioned distribution

| Rhyme type | Vowel quantity | Contrastive tone categories in Ueda's basic system | Source contours |
|---|---|---|---|
| Plain rhyme | long vowel/diphthong or short vowel + sonorant coda | all five | [24], [34], [33], [21], [52] |
| Checked rhyme | long vowel/diphthong + stop/glottal coda | low-falling and high-falling only | [21], [52] |
| Checked rhyme | short vowel + stop/glottal coda | high-rising and mid-level only | [34], [33] |

The five basic tones are full rising [24], high rising [34], mid level [33], low falling [21] and full falling [52] (pp. 106–108). Ueda explicitly states that not all five tones contrast in every syllable type (pp. 106–107).

### Restricted sixth-tone analysis and connected-speech variation

Ueda reports variability between five- and six-tone descriptions. The putative sixth low-level [22] category is restricted to a subset of onsets and overlaps substantially with the full-rising category; it does not create a robust sixth contrast across the lexicon. In non-final/connected contexts, [24], [23] and [22] may vary, with [22] more common in some positions; isolated words more often show [24] (pp. 106–110). Preserve the five-tone base plus a typed context-conditioned surface variant; do not hard-code six contrastive tones.

### Orthographic C+w sequences are not automatically labialized onsets

Ueda §2.3 (pp. 100–101) explicitly says spoken Vientiane has no phonological consonant clusters, despite written consonant-letter sequences. In the examined examples, written C-w sequences may correspond to a rhyme glide /-ua-/ or to deletion of /w/. This directly differs from Erickson's unit-labialized-phoneme analysis. Keep these source analyses separate until variety, lexeme and orthographic pattern are reconciled.

**Source locator:** Ueda (1994), [full J-STAGE PDF](https://www.jstage.jst.go.jp/article/gengo1939/1994/106/1994_106_95/_pdf), especially pp. 96, 100–108, 110–112. The three-diphthong inventory's middle symbol remains OCR-uncertain and has not been guessed.
## 8. Source-faithful IPA tone-contour transcription

Ueda's full-text tone tables report the five basic central-Vientiane contours in numeric pitch levels (pp. 106–108): [24], [34], [33], [21], and [52]. The paper defines the five levels from lowest to highest (1–5, p. 107 note 12). The canonical tone registry now converts those levels explicitly to IPA tone letters:

| Tone category | Ueda contour | IPA tone-letter rendering | Registry use |
|---|---:|---|---|
| Low-rising | [24] | ˨˦ | high/middle-class live, unmarked; middle-class mai catawa |
| High-rising | [34] | ˧˦ | low-class live unmarked; high/middle-class dead short |
| High-mid | [33] | ˧ | mai ek across classes; low-class dead short |
| Low-falling | [21] | ˨˩ | high/middle-class dead long; high-class mai tho |
| High-falling | [52] | ˥˨ | low-class dead long; middle/low-class mai tho; middle mai ti |

The conversion is a documented transcription convention: numeric level 1–5 maps to the IPA tone letters ˩ ˨ ˧ ˦ ˥. It does not claim new instrumental measurements or erase Ueda's reported contextual variation. The study's field sample is one 46-year-old Haysok informant, so these contours remain scoped to that central-Vientiane analysis rather than a universal Lao standard.

The previous registry contour strings did not encode Ueda's numeric levels consistently. data/lao/tone_rules.csv, the shared browser fixture and generated browser mirror have been updated together. A registry test locks the five-category mapping to the source values.

**Benchmark distinction:** MekongPhon/Kerr seed-lexicon IPA uses its own transcription conventions. The benchmark therefore reports full tonal IPA and isolated tone-only accuracy separately; a mismatch against that corpus is not, by itself, grounds to overwrite the source-scoped Ueda profile.


## 9. Minor syllables and independent tone

Enfield (2007, §3.1, pp. 33–34) models the Lao word template as C₀V₀C₁V₁V₂C₂. C₀V₀, when present, is a minor syllable; it is unstressed and does not show distinctive tone independently of the major syllable. V₀ is restricted to short /a, i, u/ without a length contrast, and C₀ belongs to a restricted onset subset. Ueda (1994, pp. 95–115) separately describes a restricted non-final open /a/ syllable as unstressed and neutral in tone in the central Vientiane profile.

**Implementation boundary (2026-11-07):** the orthographic parser cannot yet prove that every initial short-open-/a/ shape is a minor syllable, nor does it fully encode the allowed C₀ subset. The engine therefore flags only an initial unmarked short-open-/a/ candidate followed by a major-weighted syllable in the same unspaced token. It preserves segmental IPA but marks the independent tone analysis-dependent and withholds the contour. It does **not** assign a neutral tone category or use a lexical exception list. This is a conservative candidate detector, not a complete minor-syllable parser.

**Acceptance gap:** a qualified Vientiane Lao reviewer must verify the onset restrictions, lexical/morphological conditions, and candidate examples before the selector is widened or the candidate is upgraded to a confirmed neutral syllable. The held-out MekongPhon dictionary reference is not independent adjudication and must not be used as the deciding authority.


## 10. Orthographic coda-role cross-check — 2026-11-17

The 2017 Lao Script Generation Panel proposal for the ICANN Lao Root Zone LGR provides independent cross-source evidence relevant to the unresolved ຢ chart discrepancy. Section 5.1 (printed p. 4) lists the final consonant set ກ ງ ຊ ຍ ດ ທ ນ ບ ຟ ມ ຣ ລ ວ ສ (14 graphemes), excluding ຢ. Appendix C (printed p. 23), explicitly credited to the Lao Text-to-Speech team at the e-Government Center of the Ministry of Posts and Telecommunications, maps initial /j/ to ຢ and final /j/ to ຍ. The proposal's background also notes that orthographic reforms reduced Indic-loan final consonants relative to the spoken phonology.

Interpretation: this is independent support for keeping ຢ out of the coda mapping. It is not a reason to replace the project's nine-item modern orthographic profile with 14 entries: the ICANN document is a DNS root-zone label specification, has a broader orthographic repertoire that includes ຊ ທ ຟ ສ ລ, and acknowledges simplified/unenforced language spelling restrictions. Preserve separate modern-orthography, DNS-label and historical/loanword profiles. No runtime or inventory changes are authorized by this source alone.

Evidence registry: SRC-ICANN-LAO-PROPOSAL-2017 scope expanded; CLM-LAO-ICANN-CODA-ROLE-SCOPE added; CLM-LAO-ISHIDA-CODA-CHART-CONFLICT now records the independent cross-check.

## Runtime reconciliation — open short rhymes and connected low-rising tone (2026-12-16)

Ueda (1994, pp. 96, 104–110) states that only long vowels and diphthongs form open syllables in the Vientiane profile; short vowels normally require a coda. The runtime previously allowed a short open monophthong to fall through to the generic short/dead classification. It now returns an unresolved syllable type for this environment, so a dead-short tone rule cannot be selected accidentally. The non-final unstressed /a/ minor-syllable exception remains unresolved/context-dependent rather than receiving an invented lexical tone.

For connected speech, connected_speech_tone_variants exposes the source-reported [24], [23] and [22] alternatives only when the caller explicitly supplies non_final_connected=True and the lexical tone is low-rising. It does not select one contour, change the five-category lexical inventory, or infer connected context from orthography.

Acceptance still requires lexical probes and consented acoustic evidence for exact tone × rhyme cells, as well as dialect/lexeme reconciliation for labialized onsets.


## 2026-12-16 — fail-closed handling of unknown codas

The Lao tone selector now refuses to classify a syllable as open/live when a written coda is present but has no registered final realization, or when its final is outside the explicitly modeled stop/glottal and sonorant sets. Previously, such a coda could fall through to vowel-only classification and select an open-rhyme tone rule. The conservative result is now unresolved, with the existing `TONE-NOT-ESTABLISHED-FOR-COMBINATION` diagnostic.

Regression test: unknown coda and known grapheme with empty `ipa_final` both return no syllable type and no lexical tone. This is a guard against unsupported inference, not a new Lao phonological claim. PR #312 merged as `aff67c65a2d4604e2fdfd55e0cb3ef532d41106d`; exact PR-head Verify 49805446551 and deterministic rule-profile benchmark 49805446644 passed.


## 2026-12-16 — unresolved rhyme must not match wildcard tone rules

A second guard now runs in `determine_tone`: if the rhyme classifier returns `None`, selection stops before the class-wide wildcard fallback. This prevents a future generic row from accidentally assigning tone to an unknown coda or a short open monophthong. The test injects a synthetic wildcard row and checks both unresolved environments remain analysis-dependent. PR #314 merged as `aa508199c78d54621be64b1be26e619eac35b567`; Verify 49806208359 and deterministic profile benchmark 49806208556 passed.

Together with PR #312, unknown/unclassified codas now fail closed both at rhyme classification and at tone selection. No linguistic inventory or IPA labels were expanded; the full tone × rhyme matrix remains PARTIAL.


## 2026-12-16 — machine-readable tone × rhyme distribution and labialization target policy

The source-reported rhyme distributions are now represented in `data/lao/tone_rhyme_evidence.json`, with a strict schema and regression tests.

- **Ueda (1994), central Vientiane five-tone analysis:** plain rhymes (long vowel/diphthong or short vowel + sonorant/glide coda) allow all five categories; checked long-vowel/diphthong rhymes allow low-falling and high-falling; checked short-vowel rhymes allow high-rising and high-mid only.
- **Erickson (2001), separate six-tone reference framework:** open syllables allow six tones, glottal-stop codas two, and other stop codas four. These counts are stored as a separate source analysis and are not merged with Ueda's five-tone profile.
- The register also captures Ueda's short-open-vowel and front/back glide-coda restrictions. The rows are rhyme-class distributions, not lexical word examples, do not supply item-level IPA, and do not complete the lexical tone × vowel quality × length × coda matrix.

A separate `data/lao/ukrainian_labialization_policy.json` records the conflicting source analyses and the adapter's conservative policy:
- an independently present IPA /w/ continues to use the existing Ukrainian «в» correspondence;
- a unit labialized consonant /Cʷ/ is not rewritten as «Cв»;
- a true /Cw/ sequence may be adapted only when the source/profile establishes two segments;
- unresolved written C + ວ sequences remain withheld because they may represent labialization, a rhyme glide or deletion depending on the analysis.

This is a fail-closed target policy, not a new pronunciation mapping. No Lao runtime output, IPA label, lexical item or generated artifact was changed. The full lexical matrix and specialist target-policy adjudication remain PARTIAL.

## Structured connected-speech evidence — Yanagimura (2011) — 2026-12-16

The existing contextual-tone research note is now backed by `data/lao/connected_speech_tone_evidence.json`, with a strict schema and regression tests. Yanagimura records all 25 ordered combinations of five lexical tones using nonce /maalaa/ sequences, produced by four speakers born and raised in Vientiane. The study collected 600 utterances and analyzed 568 after excluding 32 incorrect or creaky-voice productions.

- **Carryover:** assimilatory; the following tone's F0 is raised after a high-offset tone and lowered after a low-offset tone. Pooled F0 differences due to preceding tone are 51 Hz at following-syllable onset, 29 Hz at vowel onset, 11 Hz at vowel midpoint and 4 Hz at vowel offset. The preceding-tone main effect is significant at all seven measured positions.
- **Anticipation:** mostly dissimilatory and much smaller; the first-syllable F0 difference due to following tone is no more than 4 Hz at any measured position in this experiment.
- **Boundary:** these are aggregate effects from one nonce carrier-sentence design, not per-pair lexical contours, a natural conversational corpus or a predictor. The 25 sequences all use long open /aa/ and therefore add no evidence to vowel-quality × length × coda lexical cells.
- **Notation:** source labels T1–T5 and numeric contour values are not normalized to Ueda's five categories. No contour selection or IPA/Ukrainian runtime mapping is authorized.

Source: Yanagimura, *Contextual Tonal Variations in Vientiane Lao*, Journal of Mekong Societies 7(1), 1–16 (2011 issue; online record dated 2013), §§2–3, Tables 1–2, Figures 1–2.

## 2026-12-16 — Yanagimura contextual-tone evidence merge

PR [#317](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/317) merged as `4312ba55eb113dbd6fc14f8947aea13de9b9d9a2`; exact-head Verify [49821116595](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49821116595) passed. The 25 ordered-pair source register, 4-speaker/600-collected/568-analyzed sample metadata and aggregate carryover/anticipatory findings are now machine-readable and tested. This closes source-evidence engineering only. No per-pair contour predictor, lexical/rime cells, runtime tone selector or Ukrainian mapping was added. The complete lexical tone × vowel × length × coda matrix remains PARTIAL.

## Lexical tone/rhyme probes — Cole (2016) — 2026-12-16

`data/lao/lexical_tone_rhyme_probes.json` now records four exact lexical probe pairs from Cole's own field notes (Cole's §2 note says unlabeled examples are his field-note data):

- Quantity: `can` ‘moon’ vs `caːn` ‘plate’; `pʰɛ̄` ‘goat’ vs `pʰɛ̄ː` ‘to spread/multiply’.
- Tone: `pâː` ‘aunt’ vs `pāː` ‘forest’; `kʰōp` ‘meet’ vs `kʰop` ‘bite’.

The same register keeps Cole's report of Osatananda (1997) tone distribution separate from Cole's own field-note examples: CVV/CVSon permit five categories; CVVObs permits mid-fall/high-fall; CVObs permits high/mid; non-final CV is reported as mid-only. These rows are marked `SECONDARY_REPORT_NOT_PRIMARY_TEXT`; the Osatananda dissertation itself has not been inspected directly in this pass.

The lexical forms and diacritics remain in source notation; `ipa` and Ukrainian adaptation are null. These examples add source-located probes but do not fill lexical tone × vowel quality × quantity × coda cells or justify runtime tone assignment. The full matrix remains PARTIAL.

## Cole lexical-probe merge verification — 2026-12-16

PR [#318](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/318) merged as `7ed2980e386e9e7d9d2dc4f9eccca36764c661c6`; exact-head Verify [49823532871 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49823532871). Four Cole field-note pairs and five secondary Osatananda distribution statements are now schema-validated. This adds sparse source-located probes only; it does not complete lexical cell coverage or authorize runtime tone selection.


## 2026-12-16 — Ueda (1994) source-located lexical tone × rhyme probes

The J-STAGE full PDF was inspected as page images for printed pp.107–108. Nine lexical examples have been registered in `data/lao/ueda-1994-lexical-tone-rhyme-probes.json`, with a strict schema and regression tests. The examples include all five labels in Ueda's basic central-Vientiane tone system, plus the source's long-checked and short-checked examples:

- Plain long rhymes: low-rising /pàa/ ‘fish’ [24]; high-rising /múu/ ‘hand’ [34]; high-mid /paa/ ‘forest’ [33]; low-falling /nàa/ ‘face’ [21]; high-falling /bâan/ ‘village’ [52].
- Long checked rhymes: low-falling /hàak/ and high-falling /hâak/.
- Short checked rhymes: high-rising /hét/ and high-mid /hèt/.

The register preserves Ueda's source romanization, tone labels and numeric five-level contours. It does not normalize the source's bracketed phonetic forms into project IPA. The sample remains one 46-year-old Haysok informant and nine examples, not a balanced lexical tone × vowel × length × coda inventory. No runtime tone assignment, connected-speech contour selection or Ukrainian adaptation is enabled. The remaining lexical matrix requires more source-located words for each vowel and coda combination, with dialect/speaker metadata and independent adjudication.


## 2026-12-16 — Erickson (2001) bibliographic correction

The earlier source registry date 1996 was incorrect. The paper is Blaine Erickson (2001), “On the Origins of Labialized Consonants in Lao,” in *Papers from the Sixth Annual Meeting of the Southeast Asian Linguistic Society*, edited by Karen L. Adams and Thomas John Hudak, pp. 135–148 (Arizona State University, Program for Southeast Asian Studies). The SEALang proceedings record and Glottolog reference 100856 agree on 2001. The source ID is now `SRC-ERICKSON-LAO-2001`, and the canonical SEALang PDF URL is used. This changes bibliographic metadata only; the unit-labialized-phoneme analysis remains source-scoped and in conflict with Ueda's treatment of the examined written C+w forms. No Ukrainian mapping is promoted.


## 2026-12-16 — Ueda lexical probes and Erickson bibliography merge verification

- PR [#320](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/320) merged as `01021a6ba5126037677966662ab2b7a5994175ee`; exact-head Verify [49835565206 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49835565206). Nine Ueda (1994) source-located lexical examples now cover all five basic tone labels plus long- and short-checked examples. Project IPA and Ukrainian adaptation remain null.
- PR [#321](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/321) merged as `98ae6a268ab07f2c8451f08bec11533560b4af48`; exact-head Verify [49836676661 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836676661). Post-merge Pages deployment [49836940961 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836940961) and pinned MekongPhon three-engine benchmark [49836941019 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836941019).
- The erroneous Erickson 1996 bibliography is corrected to the 2001 SEALS proceedings chapter and source ID `SRC-ERICKSON-LAO-2001`; the test suite asserts year, publication type, page range and canonical URL. The five-tone Ueda and six-tone Erickson source analyses remain separate; unit /Cʷ/ Ukrainian adaptation remains unadjudicated.
- Full lexical tone × vowel × length × coda coverage and contextual surface-contour prediction remain PARTIAL. The nine Ueda examples are one-informant lexical probes, not a balanced corpus or project IPA gold.
- Post-merge main Verify run [49836941535](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836941535) was still running at the time this entry was written; the final result must be read from that run before closeout.


## 2026-12-16 — additional-source search: Vientiane lexical and connected-speech coverage

A focused literature search across Ueda (1994), Yanagimura (2011/2013), Osatananda (1997), Lao conversational corpora and recent Lao speech resources found no additional source that closes the target gap. The existing Ueda distributional rows are consistent with the full-text review:

- **Live rhymes:** all five lexical tone categories are reported.
- **Long checked rhymes:** low-falling and high-falling only.
- **Short checked rhymes:** high-rising and high-mid only.
- **Quantity/shape:** nine short–long monophthong pairs and three diphthongs are described; short vowels generally require a coda, with a restricted unstressed non-final open /a/ exception.

These are source-level distributional statements from Ueda's one Haysok informant, not a balanced word-level dataset. The current `tone_rhyme_evidence.json` already represents these rhyme-class distributions, so no duplicate evidence rows or runtime rules were added.

**Additional leads and why they do not fill the gap:**

- Osatananda (1997), *Tone in Vientiane Lao*, has no inspectable full text or abstract in the searched record; no lexical cells can be extracted.
- Enfield (2015), [“Other-initiated repair in Lao”](https://doi.org/10.2478/OPLI-2014-0006), analyzes video-recorded Lao conversation and phrase-final particles, but the available source description does not establish Vientiane speaker provenance or tone-aligned phonetic measurements.
- MekongPhon (2026) reports 367,000 Lao orthography–IPA pairs and public release, but the available description does not establish Vientiane subset provenance, dialect labels, speaker/style metadata, audio availability, IPA tone/length conventions or the precise data license. It remains a discovery lead, not independent Vientiane IPA gold.
- Recent Lao TTS/prosody papers describe synthesis or model outputs, not a source-located Vientiane natural-speech corpus with lexical token annotations.

**Result:** no new source-backed lexical IPA, per-token F0 or Vientiane conversational contour values were added. The central acceptance criteria remain PARTIAL: balanced lexical tone × vowel × quantity × coda coverage; speaker-linked lexical acoustic contours; focus/particle intonation in Vientiane speech; and rights-cleared audio. Do not transfer Thai, other Lao dialects, or unlabeled large-corpus pairs into the Vientiane target profile.


## 2026-12-16 — additional-source search and current-main verification

Documentation reconciliation PR [#324](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/324) has merged. Current `main` is `decac5ec31ae978d012548311437ed4a3eb7b00a`; hosted Verify [49904015654 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49904015654).

A focused literature search across Ueda (1994), Yanagimura (2011/2013), Osatananda (1997), Lao conversational corpora and recent Lao speech resources found no additional source that closes the target gap. The existing Ueda distributional rows are consistent with the full-text review:

- **Live rhymes:** all five lexical tone categories are reported.
- **Long checked rhymes:** low-falling and high-falling only.
- **Short checked rhymes:** high-rising and high-mid only.
- **Quantity/shape:** nine short–long monophthong pairs and three diphthongs are described; short vowels generally require a coda, with a restricted unstressed non-final open /a/ exception.

These are source-level distributional statements from Ueda's one Haysok informant, not a balanced word-level dataset. The current `tone_rhyme_evidence.json` already represents these rhyme-class distributions, so no duplicate evidence rows or runtime rules were added.

**Additional leads and why they do not fill the gap:**

- Osatananda (1997), *Tone in Vientiane Lao*, has no inspectable full text or abstract in the searched record; no lexical cells can be extracted.
- Enfield (2015), “Other-initiated repair in Lao,” analyzes video-recorded Lao conversation and phrase-final particles, but the available source description does not establish Vientiane speaker provenance or tone-aligned phonetic measurements.
- MekongPhon (2026) reports 367,000 Lao orthography–IPA pairs and public release, but the available description does not establish Vientiane subset provenance, dialect labels, speaker/style metadata, audio availability, IPA tone/length conventions or the precise data license. It remains a discovery lead, not independent Vientiane IPA gold.
- Recent Lao TTS/prosody papers describe synthesis or model outputs, not a source-located Vientiane natural-speech corpus with lexical token annotations.

**Result:** no new source-backed lexical IPA, per-token F0 or Vientiane conversational contour values were added. Acceptance remains PARTIAL: balanced lexical tone × vowel × quantity × coda coverage; speaker-linked lexical acoustic contours; focus/particle intonation in Vientiane speech; and rights-cleared audio. Do not transfer Thai, other Lao dialects, or unlabeled large-corpus pairs into the Vientiane target profile.


## Licensed Vientiane audio candidate: IARPA Babel Lao (LDC2017S08) — 2026-12-17

The already-registered LDC2017S08 source is a meaningful candidate for future connected-speech acoustic work, but it does not close the lexical tone–rhyme matrix by itself.

| Dimension | Verified catalogue/LSP evidence | Remaining limitation |
|---|---|---|
| Variety | LDC catalogue identifies the Vientiane dialect region; LSP §1 selects Vientiane and §2 specifies native-speaker recruitment | Per-speaker locality and individual dialect labels must be checked in the delivered package |
| Speech style | Approximately 207 hours of conversational and scripted telephone speech recorded in 2013 | Telephone channel, task and recording conditions require stratification; not equivalent to controlled citation-form elicitation |
| Speakers | Ages 16–60 and approximately equal gender distribution at catalogue level | Exact speaker count, per-speaker demographics and token distribution not yet inspected |
| Audio/transcripts | 8 kHz/8-bit A-law SPHERE and 48 kHz/24-bit PCM WAV; UTF-8 transcripts | No token-level F0 or voice-quality annotation is specified in the public catalogue/LSP; audio must be acquired and measured |
| Phonemic notation | LSP §7 says word phonemic transcriptions use X-SAMPA; §6 describes dictionary/POS-guided word segmentation | Presence, completeness and alignment of those files in the actual package must be verified; X-SAMPA is not the project's adjudicated IPA gold |
| Tone analysis | LSP §§8.3 and 10 adopt a six-tone database analysis and discuss reduced/underspecified tone | Keep distinct from Ueda's five-tone account; no deterministic lexical tone rule follows from this document alone |
| Rights | Separate LDC agreements exist; the non-member agreement is non-commercial and prohibits redistribution | Must obtain and sign the correct agreement; no data or bulk derivatives can be hosted in this repository under the non-member terms |

**Permitted next research step:** after licensed acquisition, privately inspect the package manifest and speaker/demographics files, verify the X-SAMPA and orthographic transcript tiers, align a small balanced sample to audio, then measure F0 and duration by speaker, lexical item, rhyme/coda, tone and discourse position. Preserve raw files outside this public repository and publish only outputs explicitly allowed by the agreement.

**Current matrix status remains PARTIAL:** the LDC corpus is an audio candidate with potentially useful word-level phonemic metadata, not a complete lexical tone × vowel length × coda × speaker × prosodic-position matrix and not an independently adjudicated IPA gold set.


**Verification closeout:** LDC source/claim/test commit `17be501f99bf368ff23a9b1f4d39e40e9aa8ac53` passed exact-head Verify [49925067625 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49925067625). The evidence/test commit `17be501f99bf368ff23a9b1f4d39e40e9aa8ac53` is the verified code/data checkpoint; subsequent commits only synchronized documentation. See current PR #325 for the latest documentation revision. Local pytest was blocked by DNS failure resolving github.com.


## Ueda (1994) — Vientiane Lao tone licensing by live/checked rhyme — 2026-12-17

The existing SRC-UEDA source record now captures the full-text rhyme/tone restrictions rather than only the abstract-level inventory.

| Rhyme type | Permitted tone categories in Ueda's five-tone base analysis |
|---|---|
| Live (open, nasal-coda or glide-coda) | All five: low-rising [24], high-rising [34], high-mid level [33], low-falling [21], high-falling [52] |
| Short checked (/p, t, k, ʔ/) | High-rising [34] and high-mid level [33] |
| Long checked (/p, t, k, ʔ/) | Low-falling [21] and high-falling [52] |

Ueda's core inventory is nine vowel qualities with short/long pairs and three diphthongs /ia, ɯa, ua/. Long vowels and diphthongs may be open; short vowels ordinarily require a coda. The nine phonological codas are /p, t, k, ʔ, m, n, ŋ, y, w/. The paper gives lexical examples and contour descriptions, but they are not instrumental F0 measurements and no accompanying audio or token-level acoustic dataset is supplied.

**Scope:** one 46-year-old Haysok informant, born and raised in central Vientiane. These constraints are source-scoped descriptive evidence, not a balanced lexical corpus or multi-speaker acoustic cross-product. Keep Ueda's five-tone account separate from the six-tone LSP database analysis and from other Lao varieties. No new runtime rule or IPA gold is introduced.


## Ueda (1994) tone-rhyme evidence verification closeout — 2026-12-17

- Evidence/test head: 5f724c8dfe2129929bd52c5a9093e2f6897370df.
- Exact Verify [49997026161 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49997026161): 400 Python tests, 211 Node/browser-engine tests, 30 Chromium UI tests, evidence/data audits, generated-data reproducibility and built-page/relative-asset checks.
- This verifies the expanded SRC-UEDA source scope, linked claim and regression test. It does not provide multi-speaker lexical acoustic measurements or complete tone × vowel × quantity × coda coverage.
- PR #325 remains open and unmerged; PR #145 remains untouched. No deployment was performed.
