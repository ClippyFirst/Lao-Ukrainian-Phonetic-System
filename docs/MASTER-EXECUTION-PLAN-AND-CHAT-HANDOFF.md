## Research continuation — contextual Vientiane tone evidence (2026-12-16)

- Starting `main`: `0437b78c796db09ff8a8386a01ba3b93f91dc2b2`; work branch: `research/record-yanagimura-contextual-tone-evidence-2026-12-16`.
- Inspected the primary journal PDF for Yanagimura (2011), *Contextual Tonal Variations in Vientiane Lao*, Journal of Mekong Societies 7(1), pp. 1–16. The article records all 25 ordered pairs of five tones using nonce /maalaa/ long-open-/aa/ sequences; four native speakers born and raised in Vientiane; 600 recordings, 568 analyzed; F0 sampled at seven positions.
- Recorded bounded results: preceding-tone carryover is significant at all seven positions, with pooled differences 51/29/11/4 Hz from following-syllable onset to vowel offset; anticipatory effects are smaller (pooled maximum 4 Hz) and mostly dissimilatory. These are contextual F0 effects, not lexical-tone category changes.
- Updated the existing Yanagimura source row to the journal landing page and expanded the existing contextual-tone claim. Expanded the tone–rhyme matrix and completion register with method, scope, limitations and acceptance criteria. No duplicate source or claim IDs.
- No runtime rule, IPA gold, lexical rhyme cell, benchmark score or generated artifact was added: the study uses only long open /aa/ nonce sequences and cannot support coda/rime or vowel cross-product claims. It does not provide deterministic per-word surface-contour selection.
- Exact PR-head and post-merge CI are pending. Local checkout/tests remain unavailable in this environment (GitHub DNS resolution failed); do not report local test success.
- Remaining Lao work: source-backed lexical tone × vowel-length × coda cells and lexical examples; Ueda/Erickson dialect reconciliation; qualified review of labialized onset Ukrainian rendering; independent IPA/audio gold; full lexical/contextual tone implementation.

## Documentation closeout checkpoint — 2026-11-17

- Latest fully verified main before this final status-only documentation sync: `7b480dc22c82d21d57eff63513aac336cd42b087`; exact-main Verify #4649 / [run 44088320092 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44088320092). Test totals: 359 Python, 205 browser-engine, 30 Chromium UI; all configured schema/evidence, external-G2P, build, reproducibility and built-page checks passed.
- PR #253 merged by squash as `fc61f5413ad26cfd95ad774b00fb80a3853d2d2a`; exact PR Verify #4640 / run 44087573689 and post-merge Verify #4641 / run 44087819259 both passed. Pages Deploy #107 / run 44087819410 succeeded on the merge commit.
- Current LOC evidence and Note 10 parser guard are described in the preceding checkpoint. The source-role derivation remains blocked; no runtime phonological mapping or IPA gold was added.
## Latest mainline checkpoint — PR #253 merged (2026-11-17)

- PR [#253](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/253) merged by squash as `fc61f5413ad26cfd95ad774b00fb80a3853d2d2a`; starting main was `aae9a7f2eb688932dc8d3bede390a1f7e4185a0e`.
- Exact PR-head Verify #4640 / [run 44087573689 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44087573689) on `027e850247ce52b8e76af2629fa493bab8784437`; exact post-merge main Verify #4641 / [run 44087819259 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44087819259) on the merge commit.
- Exact-head test totals: 359 Python, 205 browser-engine, 30 Chromium UI; IPA-gold schema, repository/data/evidence audit, external-G2P syntax/CLI, build, canonical data generation, generated-data reproducibility and built-page/relative-asset checks all passed.
- LOC evidence: preferred 2012 Word source gives `ຄຼິສຕຽນ (khitsatīan)`; published 2012 PDF conflicts with `ຫຼັກສາດ (khitsatān)`. LOC says to use Word rather than PDF when copying data. The 1997 PDF text layer yields romanized `khitsatian`, but not a reliable Lao-script form.
- Runtime regression confirms `analyze("ຄຼິສຕຽນ")` remains one unresolved token with no IPA/Ukrainian guess. This is a fail-closed negative test, not automatic source segmentation. Manual source roles in the Latin crosswalk remain; automatic Note 10 source-role derivation is PARTIAL/BLOCKED.
- Registry: 83 unique sources / 109 unique claims; no duplicate IDs, malformed CSV rows or missing claim-source references. No runtime phonological mapping, IPA gold, model, corpus, dictionary or generated data changed.
## Current continuation — LOC 2012 Word/PDF Note 10 discrepancy (2026-11-17)

- Starting main for this continuation: `aae9a7f2eb688932dc8d3bede390a1f7e4185a0e` (PR #251 and documentation closeout PR #252 merged). Exact-main Verify #4611 / run 44086036717 succeeded on PR #251 merge commit `8945c94f3a0a6f44f6bdfb6cbad7bdcf99c9402d`; subsequent main Verify #4615 / run 44086592131 succeeded on `aae9a7f2eb688932dc8d3bede390a1f7e4185a0e`.
- The preferred official LOC 2012 Word source gives `ຄຼິສຕຽນ (khitsatīan)` in Notes 3 and 10. The published 2012 PDF gives a conflicting Note 3/10 example `ຫຼັກສາດ (khitsatān)`. LOC's source-document index explicitly says to use Word rather than PDF when copying table data; preserve the conflict in the evidence registry rather than treating the examples as equivalent.
- The historical 1997 PDF text extraction exposes romanized `khitsatian`, but its Lao glyphs are corrupted; no exact 1997 Lao-script spelling is asserted.
- Added claim `CLM-LAO-ALA-LC-NOTE10-PDF-WORD-DISCREPANCY`, updated both source rows and the preferred-source claims. Registry integrity after the update: 83 unique sources / 109 unique claims, no duplicate IDs or missing source references.
- Added a negative runtime regression for exact Word-source Lao input `ຄຼິສຕຽນ`: current Vientiane parser must withhold the whole token as unresolved, without IPA/Ukrainian guessing. This is a fail-closed guard, not a successful source parser. The Latin romanization crosswalk still supplies the `ສ` coda/onset roles manually.
- Automatic orthographic syllabification and overlapping coda/onset role derivation remain PARTIAL/BLOCKED pending reviewed source syllable spans, further positive/negative examples and Lao-specialist adjudication. No runtime phonological mapping, IPA gold, corpus, dictionary, model or generated artifact is added.
## Current continuation — LOC Note 10 Word source inspected (2026-11-17)

- Current main at start of this continuation: 72a555df57386051321f0f7707923ae61305beed (PR #249 merged as 825d7bf91d756c7abda884e2348a8fdfd82ec31f; PR #250 docs closeout merged as 72a555df57386051321f0f7707923ae61305beed). Exact-main Verify #4562 / run 44083809194 passed on 72a555df57386051321f0f7707923ae61305beed.
- Official source document index: https://www.loc.gov/catdir/cpso/romansource.html; Lao Word source: https://www.loc.gov/catdir/cpso/romanization/lao.doc. Retrieved successfully as HTTP 200 / application/msword and inspected through content-aware document extraction.
- Exact Note 3 and Note 10 example: ຄຼິສຕຽນ (khitsatīan). The published 2012 PDF conflicts with the Word source, giving ຫຼັກສາດ (khitsatān); LOC instructs users to copy from Word rather than PDF. The 1997 PDF text layer exposes romanized khitsatian but its Lao glyphs are corrupted, so no exact historical Lao-script form is asserted. Note 3 identifies ຼ as the combining form of ລ and says it is not romanized here. Note 10 repeats the example and double-function rule; Note 1 supplies ສ = s initially and ສ = (t) as a final loanword value, explaining the t+s sequence.
- Corrected positive/negative romanization crosswalk fixtures from khitsatān / AA to khitsatīan / IA_LONG. Explicit ສ coda/onset roles remain manually supplied. The browser case ຄິຼສຕຽນ is still only Latin-mode separation and is not the exact LOC example ຄຼິສຕຽນ.
- Status: exact source example DONE_VERIFIED; supplied-role crosswalk DONE_VERIFIED as engineering only; automatic Lao source-role derivation and full Note 10 conformance remain PARTIAL/BLOCKED. No runtime, IPA or pronunciation rule inferred.
- New source registry entries/updates: SRC-ALA-LC-LAO-2012-WORD and verified historical SRC-ALA-LC-LAO-1997; added CLM-LAO-ALA-LC-NOTE10-HISTORICAL-1997. Updated CLM-LAO-ALA-LC-NOTE10-EXAMPLE and CLM-ALA-LC-SOURCE-DOC-PREFERRED. Exact-head Verify #4584 / run 44084533002 SUCCESS on 536a3c69de6b2455c172c70daa6b427b9790c4da: 359 Python, 204 browser-engine and 30 Chromium UI tests; schema/evidence audit, external-G2P, build, generated-data reproducibility and built-page checks passed. This validates engineering consistency, not automatic Lao syllabification.
## Latest verification and research status — 2026-11-17

- **Default branch:** `main` at `390302db31b56f5842696c2d81a817689635472b`.
- **Latest fully verified checkpoint before final source-registry deduplication:** `ff6b62198510fc7bb69e2b132bddcffaaa487019`; Verify #4518 / run 43971358699 completed SUCCESS on that exact SHA. All configured checks passed: IPA-gold schema, repository/evidence audit, Python tests (including new Ishida orthographic segmentation regressions), external-G2P, browser engine, build, generated-data reproducibility, Chromium UI and built-page/relative-asset checks.
- **Current evidence:** Richard Ishida (2026-04-28) distinguishes straightforward syllable segmentation from dictionary-backed word segmentation; Berment (2004) supplies a historical grammar and ambiguity graph; ICANN 2017/2025 and W3C 2026 draft supply scoped grapheme-placement evidence; Ueda (1994) remains dialect-scoped phonology. Grapheme clusters are not syllables; pre-base vowels precede the entire onset; word boundaries are separate from syllable boundaries.
- **Registry cleanup:** merged expanded Ishida metadata into the pre-existing `SRC-ISHIDA-ORTHO-2026` record, avoiding a duplicate source row. Registry after cleanup: 81 unique sources / 104 unique claims; no duplicate IDs or missing references.
- **Tests added:** `ໃຫຍ່`, `ເຫຼືອງ`, `ປະເທດ` orthographic syllable-segmentation fixtures; these are not IPA gold.
- **PR #247:** open, mergeable, unmerged; PR #145 untouched. Runtime, model, dictionary, corpus and generated artifacts unchanged; no deployment.
- **Readiness:** engineering-verified partial research prototype, not release-ready. Current exact-head CI is triggered by this final documentation/registry synchronization.


## Latest evidence/verification status — 2026-11-16 (Ueda review)

The latest branch HEAD is `866748aa69409ba777ec292b6f53ce607f122caf`. Verify #4495 / run 43962638485 passed on its parent checkpoint `8fa8aefe6759059b04781c0cf1cd49f746c090eb`; **no exact-head CI run or status is available for `866748a...` yet**. The new Ueda source/claim/audit/matrix/register/handoff updates are documentation/evidence-only, but must not be labelled exact-head verified until CI runs on this SHA. The connector's commit-run lookup returned no PR-triggered run and combined status returned no checks for this final SHA; local tests were not run.

# Current repository status — 2026-11-16 (PR #247 evidence checkpoint)

**Default branch:** `main` at `390302db31b56f5842696c2d81a817689635472b`.
**Active documentation/evidence branch:** `docs/correct-loc-note10-source-example-20261116`, latest code-bearing HEAD `3a257848ddecb6d45968eae7cbdc1d2b1fd32dd4`. Verify #4500 / run 43966297408 — SUCCESS on that exact SHA; all configured workflow steps passed, including IPA-gold schema, evidence/data audit, Python, external-G2P syntax/CLI, browser engine tests, build, generated-data reproducibility, Chromium UI and built-page/relative-asset checks.. PR [#247](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/247) remains open, mergeable and unmerged; the branch is 89 commits ahead / 0 behind main, with 8 changed files. Scope is documentation/evidence only; no runtime, corpus, model, dictionary or generated artifacts changed.
**Latest exact-head verification:** Verify #4493 / [run 43962408396 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43962408396) passed on `268fc506b6dcecce5e8fbfac0c6d483d95e277e3`. All workflow steps succeeded: IPA-gold schema, repository/data/evidence audit, Python tests, external-G2P harness syntax/CLI, locked browser dependencies, browser engine tests, build/canonical-data generation, generated-data reproducibility, real Chromium UI tests against the built site, and built-page/relative-asset checks. The preceding intermediate Verify #4492 / run 43962315009 also passed on `0e5b3900599e9f246b5d3a26d1a1cbec4e00472e`; earlier exact-head Verify #4485 passed on `29e8e24d...`. No local test run is claimed.
**Latest evidence:** the 2025 UNGEGN WGRS report records draft Lao toponymy guidelines still being finalized as of July 2024; the WG-reviewed 2026 approval-process document describes national implementation, formal submission, WG-RS review and plenary stages. Neither proves Lao's draft was finalized or approved. The UNGEGN index lists Lao v4.0 (2013) under "Other languages/scripts", not among the 30 UN-recommended systems.
**LOC Word source retrieval:** the official source-document page confirms that the Lao Word file is preferred. The exact `https://www.loc.gov/catdir/cpso/romanization/lao.doc` remains uninspected: the web reader rejects `application/msword`, and direct download failed. PDF/text-layer evidence is not represented as Word-source verification.
**Separate architecture PR:** [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145) remains open, divergent and non-mergeable (24 ahead / 374 behind; 13 files). Its neural-first CLI/Python default conflicts with the adopted deterministic-default contract. The useful typed IPA stage-one API was selectively implemented in PR #165; no wholesale port or merge is warranted.
**Readiness:** engineering-verified partial research prototype; not release-ready. Vientiane phonological constraints are now better evidenced by Ueda (1994), but orthographic syllabification and Note 10 automatic source-role derivation remain incomplete. Note 9 lexical policy/rights/adjudication, Note 6 Ukrainian target adaptation, independent IPA gold (0 examples), Lao specialist review, authoritative Lao-specific RTGS and manual accessibility/device QA remain incomplete.

## Latest continuation checkpoint — 2026-11-16 (PR #247 evidence reconciliation)

- **Starting main:** `390302db31b56f5842696c2d81a817689635472b`.
- **Last completed exact-head verification:** Verify #4479 / run 43953117126 on `14f7b9adf3ae2f3840a507e12c9244d6d45feb79` — SUCCESS.
- **Later documentation-only checkpoint:** Verify #4483 / run 43957392309 was in progress on `157c73fae64f292db50e378b1599a797c3ac146a`; check the final PR head for its subsequent run.
- **PR #247:** open, mergeable, not merged; latest pre-ledger-refresh comparison 63 ahead / 0 behind; eight changed files.
- **Registry integrity:** 77 unique source IDs and 90 unique claim IDs; no duplicate IDs or missing claim-to-source references.
- **LOC Note 10:** 2012 romanized Note 10 example is `khitsatān`; exact Lao glyph sequence remains unresolved pending preferred Word-source or Lao-specialist verification; this does not validate automatic source syllabification or role derivation. Existing unit fixtures inject roles manually.
- **Note 9:** ordinary Lao and Pali/Sanskrit use the shortest standalone written form; other loans follow original-language division. ICU/HVULao metrics remain exploratory, not LOC conformance.
- **No runtime changes:** Pages deployment is not expected for this PR. No local test execution is claimed.
- **Unresolved acceptance:** LOC Word source retrieval; LOC-specific Note 9 policy with item-level rights and specialist adjudication; automatic Note 10 source analysis; Note 6 target correspondence; independent IPA gold; authoritative Lao-specific RTGS; qualified specialist sign-off; manual accessibility/device QA.
- **Branch/PR handling:** PR #145 is left open and untouched for owner architecture decision. No branch was deleted or force-updated.



---

# Latest continuation checkpoint — 2026-11-16 (PR #247 evidence reconciliation verified)

**Starting main:** `390302db31b56f5842696c2d81a817689635472b`.
**Working branch:** `docs/correct-loc-note10-source-example-20261116`; latest verified head `f25c846bcd1e40e9ec24df1612373338f6d7f431`.
**PR [#247](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/247):** open, not merged; 41 commits ahead / 0 behind main; documentation/evidence-only (8 files). No runtime, corpus, model, dictionary or generated artifact changes; no Pages deployment expected.
**Exact-head Verify #4463:** [run 43949816285 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43949816285): 355 Python, 204 Node and 30 Chromium tests passed; IPA-gold schema, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks all passed.
**Evidence updates:** LOC index establishes Lao (2012) as current and 1997 as earlier reference only; Note 9's three distinct segmentation branches are recorded. LOC directs copying from Word source files, but the linked Lao `lao.doc` could not be retrieved and remains uninspected. HVULao_NLP article and dataset license scopes are separated; no corpus text/model/dependency was imported.
**Remaining acceptance:** Note 9 rights-cleared, source-located and Lao-specialist-adjudicated examples; Note 10 automatic source-role derivation; Note 6 target adaptation; independent IPA gold (0 examples); authoritative Lao-specific RTGS; qualified specialist and manual accessibility/device review. Repository remains an engineering-verified partial research prototype, not release-ready.
**Other PR:** #145 remains open, divergent and non-mergeable; do not merge/rebase without owner-level architecture decision. No user branches deleted or force-updated.

---

# Latest continuation checkpoint — 2026-11-16 (PR #246 merged; LOC Note 10 source form reverified)

**Starting main:** `8e8622b007452c20f68dfbfed1edcb709d6bdc41`.
**PR [#246](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/246):** merged by squash as `390302db31b56f5842696c2d81a817689635472b` from `9570180b100e06538251f96504223deaa06057fd`.
**Current main Verify:** push run [43933702934 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43933702934): 355 Python, 204 Node and 30 Chromium tests passed; IPA-gold schema, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks passed.
**PR exact-head Verify:** [run 43933464076 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43933464076), same test counts and configured gates.
**Deployment:** documentation-only PR; no production files changed. Pages #106 remains the current deployed runtime checkpoint from `8e8622b007452c20f68dfbfed1edcb709d6bdc41`; no new Pages deployment expected.
**Note 10 source correction:** LOC 2012 Note 10 gives romanized example `khitsatān` (also repeated in Note 3), but the exact Lao glyph sequence remains unresolved: current PDF text extraction and rendered display have not been reconciled, and the preferred Word source remains unavailable. The prior assertion `ຫຼັກສາດ` is withdrawn pending direct Word-source or Lao-specialist verification. The crosswalk unit tests manually supply source roles; the code still does not derive those roles from the Lao word. The browser test using `ຄິຼສຕຽນ` remains only a Latin-mode separation guard, not Note 10 coverage.
**Branch/PR inventory:** 114 branch refs across two API pages; PR #247 is this documentation correction and PR #145 is the only other open PR. PR #145 is divergent, 24 ahead / 374 behind current main, 13 changed files; retain as an owner-level architecture decision. No user branches deleted or force-updated.

## Current continuation ledger

| Workstream | Status | Evidence / acceptance |
|---|---|---|
| ALA-LC Note 8 | DONE_VERIFIED + DEPLOYED | PR #241 merged; Pages #105/#106 passed post-deploy smoke tests. |
| ALA-LC Note 9 | PARTIAL / BLOCKED | ICU/HVULao comparative baseline is merged; LOC policy, item-level rights and Lao-specialist adjudication remain. |
| ALA-LC Note 10 | PARTIAL / fail-closed | LOC 2012 romanized example is `khitsatān`; exact Lao glyph sequence is unresolved pending Word-source or Lao-specialist verification; tests manually supply cross-syllable roles; automatic source-role derivation remains unverified. |
| ALA-LC Note 6 | PARTIAL / fail-closed | Initial-ayn source trace exists; Ukrainian target correspondence remains unapproved. |
| Independent IPA gold | BLOCKED | 0 independently adjudicated examples; issue #99 remains open. |
| Lao specialist review | BLOCKED | No qualified independent sign-off. |
| Lao-specific RTGS | BLOCKED | No authoritative complete Lao-specific adaptation table. |
| Accessibility/device QA | PARTIAL | Automated Chromium coverage exists; human screen-reader, keyboard-only and device QA remain. |
| PR #145 neural-first architecture | DEFERRED / owner decision | 24 ahead / 374 behind; do not merge or rebase without architecture decision. |

---

# Latest continuation checkpoint — 2026-11-16 (PR #245 merged; Note 9 baseline verified)

**Starting main:** `8e8622b007452c20f68dfbfed1edcb709d6bdc41` (PR #245 squash merge).
**Merged PR:** [#245 — ICU Lao word-boundary baseline](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/245); tested head `199787c9e5a41071134188b01523cd25c26e2ada`.
**Merged research branch:** `research/icu-lao-wordbreak-baseline-20261116` (preserved after PR #245; two post-merge correction commits remain on that branch). **Current reconciliation branch:** `docs/post-pr245-mainline-reconciliation-20261116`.
**Exact-head verification:** Verify #4427 / [run 43932311368 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43932311368) passed 355 Python, 204 Node and 30 Chromium tests; IPA-gold schema, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks all passed.
**Post-merge verification:** main Verify #4428 / [run 43932522643 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43932522643) passed the same 355 Python, 204 Node and 30 Chromium tests and all configured gates.
**Pages deployment:** Pages Deploy #106 / [run 43932522626 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43932522626) deployed current main `8e8622b007452c20f68dfbfed1edcb709d6bdc41` to [the public site](https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/); deployment and post-deploy HTTP smoke tests passed. PR #245 changed tests and research tooling but no production runtime logic.
**Note 9 result:** on 839/1,000 exactly aligned HVULao_NLP pairs / 49,608 within-Lao candidate boundaries, greedy longest-prefix F1=0.8636 and naive shortest-prefix F1=0.5129. These are filtered exploratory metrics, not comparable to the paper's 0.75 model F1; neither implements LOC Note 9. The offline script and five unit tests are now merged.
**Note 10 source form:** LOC 2012 Note 10 gives romanized example `khitsatān`; exact Lao glyph sequence remains unresolved because available PDF extraction and display have not been reconciled. The source's syllable-role analysis is not independently adjudicated. The `ຄິຼສຕຽນ` browser test is mode-separation only; the positive/negative `khitsatān` unit fixtures supply roles manually. Automatic source-role derivation remains PARTIAL.
**Repository inventory:** 113 refs (112 non-main plus main) including the research and reconciliation branches; only PR #145 was open before this post-merge documentation PR. PR #145 remains divergent, 24 ahead / 373 behind, 13 files. No user branch was modified or deleted.

## Current continuation ledger

| Workstream | Status | Evidence / acceptance |
|---|---|---|
| ALA-LC Note 8 | DONE_VERIFIED + DEPLOYED | PR #241 merged; Verify #4383/#4384 passed; Pages #105 and #106 deployments passed post-deploy HTTP smoke tests. |
| ALA-LC Note 9 | PARTIAL / BLOCKED | Offline ICU/HVULao baseline and tests merged in PR #245; no corpus/dictionary imported. LOC policy, source-item rights and Lao-specialist adjudication remain. |
| ALA-LC Note 10 | PARTIAL / fail-closed | Synthetic `khitsatān` crosswalk fixtures supply roles manually; browser test is mode-separation only. Automatic LOC source-role derivation remains unresolved. |
| ALA-LC Note 6 | PARTIAL / fail-closed | Initial-ayn source trace exists; Ukrainian target correspondence remains unapproved. |
| Independent IPA gold | BLOCKED | 0 independently adjudicated examples; issue #99 remains open. |
| Lao specialist review | BLOCKED | No qualified independent sign-off. |
| Lao-specific RTGS | BLOCKED | No authoritative complete Lao-specific adaptation table. |
| Accessibility/device QA | PARTIAL | Automated Chromium coverage exists; human screen-reader, keyboard-only and device QA remain. |
| PR #145 neural-first architecture | DEFERRED / owner decision | 24 ahead / 373 behind; do not merge or rebase without architecture decision. |

# Latest continuation checkpoint — 2026-11-16 (PR #243 merged; Note 9 evidence assessment reconciled)

**Starting main:** `b5820dd03776caaa2da2257ad207839839a1c6f7`.
**PR [#243](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/243):** merged by squash as `fccff4bae4a4bbc0c7a4d2d9837a874ed72059bd` from exact tested head `6c6d54077361014f8c31d1875cbb8967c5c447bd`.
**Exact-head Verify #4391:** [run 43930231174 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43930231174): 350 Python, 204 Node and 30 Chromium tests; IPA-gold schema, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks all passed.
**Scope:** documentation/evidence only. Added HVULao_NLP v2 as a comparative segmentation candidate; added LDC and CrossAsia evidence for loanword-origin and lexicalization distinctions; no runtime code, corpus text, model or dependency imported. Pages #104 remains the runtime deployment because no deployed paths changed.
**Post-merge verification caveat:** the available GitHub integration exposed PR-triggered workflow runs but not the push-triggered main run for the merge commit. The exact tested PR head passed; a separate post-merge main run was not independently confirmed here.
**Current state:** Note 9 remains `PARTIAL / BLOCKED`; see the current romanization audit and completion register. Branch `docs/post-pr243-mainline-reconciliation-20261116` carries this post-merge documentation checkpoint.

## Current continuation ledger

| Workstream | Status | Evidence / acceptance |
|---|---|---|
| ALA-LC Note 9 | PARTIAL / BLOCKED | HVULao_NLP is a comparative segmentation candidate, not LOC gold. LDC/CrossAsia show origin-sensitive and lexicalization-sensitive spelling variation. Still need LOC-specific policy, rights-cleared examples and Lao-specialist adjudication. |
| LaoNLP | DONE_VERIFIED (rejected as drop-in) | Pinned source review in PRs #234–#235; maximum matching and mixed licensing do not implement LOC Note 9. |
| Runtime implementation | DEFERRED | No deterministic resolver is justified by available non-LOC segmentation conventions. |
| PR #145 | DEFERRED / owner decision | Neural-first proposal remains divergent (24 ahead / 371 behind main); leave untouched pending owner architecture decision. |
| IPA gold / specialist review | BLOCKED | Issue #99 remains open; 0 independently adjudicated examples, and no annotators have been recruited. |

# Latest continuation checkpoint — 2026-11-16 (HVULao_NLP assessed as Note 9 candidate)

**Starting main:** `b5820dd03776caaa2da2257ad207839839a1c6f7` (post-PR #242 Note 8 reconciliation).
**Branch:** `docs/hvulao-note9-candidate-assessment-20261116`.
**Research:** assessed HVULao_NLP v2 and the 2025 Informatica paper, including Appendix B segmentation guidelines, annotation quality process, dataset licence statement, and source-text reuse caveat.
**Finding:** the published minimal-orthographic-unit, smallest-consistent-segmentation and context-sensitive rules make HVULao a stronger comparative candidate than LaoNLP maximum matching. It still does not implement LOC's specific Pali/Sanskrit and other-loanword boundary clauses. LDC and CrossAsia evidence also confirms that Indic-vs-recent-loan spelling and lexicalization can vary by lexeme/context; source-origin metadata must be curated, not inferred from ຣ/ລ. No runtime dependency, model or corpus data imported.
**Status:** Note 9 remains `PARTIAL / BLOCKED`; the next acceptance is a LOC-specific policy and rights-cleared, source-located, specialist-adjudicated examples across native compounds, productive morphology, particles and loanword classes.

## Continuation ledger

| Workstream | Status | Evidence / acceptance |
|---|---|---|
| ALA-LC Note 9 | PARTIAL / BLOCKED | HVULao_NLP is now a comparative candidate; not a LOC gold set. Reconcile item-level rights and adjudicate LOC-specific loanword rules before implementation. |
| LaoNLP | DONE_VERIFIED (rejected as drop-in) | Pinned source review already recorded in PRs #234–#235; maximum-match and mixed licensing remain disqualifying for direct adoption. |
| Runtime implementation | DEFERRED | No safe deterministic resolver can be inferred from the available non-LOC annotation convention. |

# Latest continuation checkpoint — 2026-11-16 (PR #241 merged; ALA-LC Note 8 implemented)

**Starting main:** `c8ef2d8725b9e595bab2f2c4ea369517720590a8`.
**Implementation branch:** `feat/ala-lc-note8-lao-digit-route-20261116` (preserved after merge); **reconciliation branch:** `docs/post-merge-note8-reconciliation-20261116`.
**PR [#241](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/241):** merged by squash as `841826ce9981b1c09aa98179c790c63db1b2c982`. Exact-head Verify #4383 / [run 43918104933 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43918104933).
**Scope:** a distinct Lao-source → Arabic-numeral function for ALA-LC 2012 Note 8, plus a separate UI result panel. It maps only Lao digits U+0ED0–U+0ED9, preserves all other text and separators, and does not change the phonetic pipeline, BGN/PCGN CLDR route, or direct Latin ALA-LC parser.
**Evidence:** LOC primary source, [ALA-LC Lao Romanization Table (2012), Note 8](https://www.loc.gov/catdir/cpso/romanization/lao.pdf). Tests cover all ten digits, mixed-script text, ASCII digits, punctuation, tabs and CRLF.
**Verification:** exact-head Verify #4383 / [run 43918104933 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43918104933) passed 350 Python tests, 204 Node tests and 30 Chromium tests; IPA-gold schema, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks also passed. Note 8 is DONE_VERIFIED and merged. Post-merge main verification and deployment confirmation remain.
**Repository inventory after merge:** `main` is `841826ce9981b1c09aa98179c790c63db1b2c982`; paginated branch search returned 108 refs (107 non-main plus main). PR #242 is the current documentation-only post-merge reconciliation; PR #145 is the only other open PR.
**PR #145:** remains divergent, 24 ahead / 369 behind; leave untouched pending owner-level architecture decision.

## Current continuation ledger

| Workstream | Status | Evidence / acceptance |
|---|---|---|
| ALA-LC Note 8 Lao digits | DONE_VERIFIED (PR #241 exact-head) | Typed Lao-source numeral-only route, separate UI output, copy action and unit/browser regressions; Verify #4383 passed. Phonetic passthrough remains unchanged. Post-merge main workflow/deployment confirmation remains. |
| ALA-LC Note 9 lexical/loanword boundaries | BLOCKED / PARTIAL | LOC shortest-standalone-form and loanword policies need a reviewed, rights-cleared lexical resource and specialist policy. LaoNLP maximum matching is not equivalent. |
| ALA-LC Note 10 automatic source roles | PARTIAL / fail-closed | The browser regression is mode-separation only; explicit crosswalk fixtures supply roles manually. The exact LOC source-script example and automatic role derivation still need specialist-confirmed evidence. |
| ALA-LC Note 6 initial ayn | PARTIAL / fail-closed | Source trace exists; Ukrainian target correspondence is not approved. |
| Independent IPA gold | BLOCKED | 0 independently adjudicated examples; requires qualified annotators and adjudication. |
| Lao specialist review | BLOCKED | No qualified independent sign-off. |
| Lao-specific RTGS | BLOCKED | No authoritative complete Lao-specific adaptation table. |
| Accessibility/device QA | PARTIAL | Automated Chromium coverage exists; human screen-reader, keyboard-only and device QA remain. |
| PR #145 neural-first architecture | DEFERRED / owner decision | 24 ahead / 369 behind; do not merge or rebase without architecture decision. |

# Latest continuation checkpoint — 2026-11-16 (PR #239 merged; live inventory reconciled)

**Starting main:** `d1b3a7a3418aca83a6cb56a291007dcb0a36479c` (PR #239 merge commit).
**PR [#239](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/239):** merged; it records the final post-merge evidence for PR #238 and synchronizes README, completion register and handoff. The commit is documentation-only; runtime code and generated assets are unchanged.
**PR #239 exact-head Verify #4341:** [run 43870653366 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43870653366).
**Post-merge main Verify #4342:** [run 43870840263 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43870840263). Both passed 350 Python, 201 Node and 29 Chromium tests; repository/evidence and IPA-gold schema checks, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks passed.
**Runtime deployment:** Pages #104 remains the deployed runtime checkpoint `e6b1d564a20b88945dc0277b8db38efcd5834c8e`; no new Pages deployment was required.
**Live branch inventory:** GitHub branch search returned 105 refs (104 non-main plus main) across two pages. No historical branch was deleted or force-updated.
**PR #145 comparison:** `main...feat/mekongphon-first-stage` is divergent, 24 commits ahead / 367 behind, with 13 changed files; leave open and untouched pending the owner-level neural-first architecture decision.

## Current stop-state

The feasible repository-side reconciliation remains complete. Open work is evidence- and specialist-dependent: independent adjudicated IPA gold (0), qualified Lao specialist review, LOC-conformant lexical/loanword segmentation with a rights-clean resource, automatic Note 10 source-role parsing, the Note 8 Lao-digit conversion route, approved initial-ayn target policy, authoritative Lao-specific RTGS and human accessibility/device QA. Do not invent linguistic outputs or merge PR #145 to bypass these gates.

**Readiness:** engineering-verified partial research prototype; not release-ready as a universal Lao-to-Ukrainian converter.

---

# Latest continuation checkpoint — 2026-11-16 (PR #238 merged; final verified state)

**Starting main:** `0f4dd825db25801bca4d350735253c5885f63ddf`.
**PR [#238](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/238):** merged by squash as `8a37cde56a318c2a9fa047a6c2b17561762e8226`.
**Exact-head Verify #4339:** [run 43870127456 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43870127456).
**Post-merge main Verify #4340:** [run 43870313284 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43870313284). Both passed 350 Python, 201 Node and 29 Chromium tests; repository/evidence and IPA-gold schema checks, external-G2P syntax/CLI, build, generated-data reproducibility and built-page checks passed.
**PRs #236–#238:** documentation-only reconciliations; no runtime code or generated runtime artifact changed. Latest Pages deployment remains #104, runtime commit `e6b1d564a20b88945dc0277b8db38efcd5834c8e`.
**Open PR:** only #145; 24 commits ahead / 365 behind at the latest comparison, divergent and `mergeable=false`; leave untouched for owner-level architecture decision.

## Final stop-state

The feasible repository-side work for this continuation is complete and verified. The remaining blockers are evidence- and specialist-dependent: independent adjudicated IPA gold (0), qualified Lao specialist review, LOC-conformant lexical/loanword segmentation with a rights-clean resource, full Note 10 automatic source-role parsing, ALA-LC Note 8 Lao-digit conversion route, approved initial-ayn target policy, authoritative Lao-specific RTGS and human accessibility/device QA. Do not fabricate linguistic outputs or merge PR #145 to bypass these gates.

**Readiness:** engineering-verified partial research prototype; not release-ready as a universal Lao-to-Ukrainian converter.

---

# Latest continuation checkpoint — 2026-11-16 (PR #237 branch inventory refresh merged)

**Starting main for PR #237:** `6512aac75cfb71c2d5f6f37a040f55739f32b14f`.
**PR [#237](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/237):** merged by squash as `0f4dd825db25801bca4d350735253c5885f63ddf`.
**Exact-head Verify #4337:** [run 43869513471 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43869513471).
**Post-merge main Verify #4338:** [run 43869727851 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43869727851). Both passed 350 Python, 201 Node and 29 Chromium tests; generated-data reproducibility and built-page checks passed.
**Branch inventory:** 102 refs at inspection (101 non-main plus main); six relevant divergent candidates compared. Only PR #145 open; 24 ahead / 365 behind, `mergeable=false`, left untouched for owner decision.
**Runtime deployment:** Pages #104 still deploys `e6b1d564a20b88945dc0277b8db38efcd5834c8e`. PRs #232–#237 after the Note 10 browser guard did not change runtime code; no new Pages deployment was required.

## Current stop-state

- All feasible repository-side work in this continuation is complete: Note 10 fail-closed integration test, LaoNLP candidate/license assessment, Notes 8–9 scope clarification, README/matrix/audit/register/handoff reconciliation, branch/PR reconciliation and exact-head/post-merge verification.
- No further automatic Note 9 or Note 10 lexical/phonological implementation is evidence-safe without a LOC-conformant reviewed segmentation policy and qualified Lao specialist input.
- Remaining blockers: independent adjudicated IPA gold (0), Lao specialist sign-off, authoritative Lao-specific RTGS adaptation, rights-clean lexical resource and manual accessibility/device QA.
- The only open PR is #145, a neural-first architecture proposal requiring owner decision; do not merge or close it unilaterally.

---

# Latest continuation checkpoint — 2026-11-16 (branch inventory refresh)

**Starting main:** `6512aac75cfb71c2d5f6f37a040f55739f32b14f`.
**Current branch inventory:** 102 refs (101 non-main plus main); only open PR is #145. No branches deleted or force-updated.
**Relevant comparisons:** six ALA-LC/romanization/MekongPhon branches individually compared; all divergent and behind current main. Direct romanization input is already present in main; older ALA-LC branches are historical snapshots, not merge candidates.
**PR #145:** 24 commits ahead / 364 behind, divergent, `mergeable=false`; leave open for owner architecture decision.
**Latest post-merge main Verify #4336:** SUCCESS, 350 Python, 201 Node and 29 Chromium tests; documentation-only PR #236.
**Audit:** [repository and branch consolidation](docs/audits/current/REPOSITORY-AND-BRANCH-CONSOLIDATION-2026-11-15.md) now records this refreshed inventory and exact comparison scope.

---

# Latest continuation checkpoint — 2026-11-16 (Notes 8–10 and LaoNLP reconciled; README/register sync)

**Starting main:** `943ff111033e7212cbbbc8615035eb94ed1c9974`.
**Runtime commit currently deployed by Pages #104:** `e6b1d564a20b88945dc0277b8db38efcd5834c8e`; subsequent PRs #232–#235 were documentation-only.
**Latest main Verify #4334:** [run 43868172458 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43868172458): 350 Python, 201 Node, 29 Chromium; IPA-gold schema, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page checks all passed.
**Merged PRs reconciled:** #231 (Note 10 browser fail-closed guard), #232 (post-merge Note 10 evidence), #233 (Notes 8–9 route boundary), #234 (LaoNLP candidate/license assessment), #235 (post-merge evidence).
**Current branch for this docs sync:** `docs/reconcile-readme-note8-10-checkpoint-20261116`; no runtime or Pages artifact changes.

## Current ledger

| Workstream | Status | Acceptance / blocker |
|---|---|---|
| Note 8 Lao numeral romanization | PARTIAL / route not implemented | Current phonetic route preserves Lao digits; ALA-LC direct mode starts from Latin. Requires a distinct Lao-source ALA-LC numeral conversion path. |
| Note 9 lexical segmentation/loanwords | PARTIAL / BLOCKED | LaoNLP maximum-match dictionary is not LOC shortest-standalone-word policy; mixed per-file licenses prevent composite bundling. Need reviewed policy and rights-clean lexicon. |
| Note 10 automatic source roles | PARTIAL / fail-closed | Browser guard rejects Lao script in Latin romanization mode; it is not the LOC example. Automatic repeated coda/onset derivation remains unverified. |
| Note 6 initial ayn target | PARTIAL / fail-closed | Source trace exists; Ukrainian target correspondence not approved. |
| Full ALA-LC | PARTIAL | Contextual vowel/ວ behavior and Notes 6, 8–10 remain incomplete. |
| Independent IPA gold | BLOCKED | 0 adjudicated examples; requires qualified independent annotators and adjudication. |
| Lao specialist review | BLOCKED | No qualified reviewer sign-off. |
| Lao-specific RTGS | BLOCKED | No authoritative full Lao-specific adaptation table. |
| Accessibility/device QA | PARTIAL | Automated browser coverage exists; human screen-reader/keyboard/device QA remains. |
| PR #145 neural-first proposal | DEFERRED / owner decision | Open, mergeable=false, 24 commits ahead / 364 behind; do not merge blindly. |

## Current readiness

Engineering-verified partial research prototype. CI and Pages are operational, but no independent IPA gold or specialist sign-off exists; do not describe the system as linguistically validated or release-ready.

---

# Latest continuation checkpoint — 2026-11-16 (LaoNLP candidate assessment merged)

**Starting main:** `285a258f93d2e9db2a56f2ff258097932306b6ef`.
**PR [#234](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/234):** merged by squash as `271bde493c2ee11e50498c06e6c3263f0ea08308`.
**Exact-head Verify #4330:** [run 43867454851 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43867454851).
**Post-merge main Verify #4331:** [run 43867656132 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43867656132). Both passed 350 Python, 201 Node and 29 Chromium tests; repository/evidence audit, IPA-gold schema validation, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks passed.
**Result:** LaoNLP was researched and registered, not imported. Its syllable tokenizer is for orthographic line-breaking; its word tokenizer uses maximum matching over a mixed-source dictionary, not the LOC Note 9 lexical rule. Mixed per-file licensing prevents treating the composite dictionary as one ready-to-bundle corpus.
**Main at PR #234 merge:** `271bde493c2ee11e50498c06e6c3263f0ea08308`. No runtime or Pages deployment change was made by PR #234.

## Updated acceptance ledger

| Workstream | Status | Acceptance / remaining blocker |
|---|---|---|
| LaoNLP candidate assessment | DONE_VERIFIED (source/license review only) | PR #234; pinned upstream code/data inspected, registry and claims updated; no integration |
| ALA-LC Note 9 lexical segmentation | PARTIAL / BLOCKED | Need LOC-conformant shortest-standalone-form and loanword-specific rules, plus a reviewed rights-clean lexicon; LaoNLP max-match is not equivalent |
| ALA-LC Note 10 automatic source roles | PARTIAL / fail-closed | The `ຄິຼສຕຽນ` browser test is mode-separation only; LOC 2012 Note 10 gives romanized example `khitsatān`; exact Lao glyph sequence remains unresolved pending Word-source or Lao-specialist verification; automatic source-role derivation and linguistic analysis still require specialist confirmation. |
| ALA-LC Note 8 Lao numeral conversion | PARTIAL / route not implemented | Current phonetic source path preserves Lao digits; direct ALA-LC input starts from Latin text |
| Full ALA-LC conformance | PARTIAL | Notes 6, 8, 9, 10 and other contextual vowel/ວ cases remain incomplete |

---

# Latest continuation checkpoint — 2026-11-16 (LaoNLP candidate assessed against ALA-LC Note 9/10)

**Starting main:** `285a258f93d2e9db2a56f2ff258097932306b6ef`.
**Research target:** LaoNLP pinned repository commit `a914f64e38ff24d67d32e37db40dad5c368ea602`, reviewed at source-code and data-file level.
**Finding:** not adopted as a drop-in Note 9/10 solution. Its syllable regex is documented as orthographic syllabification for line breaking, not a phonological source-role model; the word tokenizer uses PyThaiNLP Trie maximum matching over a four-source dictionary union, not LOC's shortest-standalone-form and loanword-specific rules. The composite dictionary has mixed licensing (BSD-style, Apache-2.0, CC BY-SA 3.0 and one supplemental file without an explicit file-level license notice). The Lao-English CSV has a separate MIT notice but is not one of the four sources used by `lao_words()`.
**Source registry and claims:** existing LaoNLP rows expanded; separate data/license rows and a methodology claim added. No external code or data imported; no runtime changes.
**Remaining:** Note 9 stays PARTIAL/BLOCKED; automatic Note 10 segmentation stays PARTIAL/fail-closed.

## Candidate assessment ledger

| Candidate | Assessment | Decision |
|---|---|---|
| `syllable_tokenize` regex | Apache-2.0 package code; includes U+0EBC in a semivowel class; intended for orthographic syllabification/line breaking; not a phonological role or lexical word segmenter | Do not use as LOC Note 10 proof or IPA adapter |
| `word_tokenize` | PyThaiNLP Trie maximum matching over Lao-Dictionary, Google spellcheck, supplemental Wannaphong list and Wiktionary 2021 | Not equivalent to LOC Note 9 shortest-standalone-form and loanword-specific policy |
| Composite dictionary | BSD-style word list, Apache-2.0 spellcheck, CC BY-SA 3.0 Wiktionary list, supplemental list with no explicit file-level license notice | Do not bundle as a single corpus without per-file rights/attribution resolution |
| Lao-English CSV | Separate MIT notice; Latin pronunciation field, not IPA; not part of the default `lao_words()` union | Not word-boundary gold; not imported |

---

# Latest continuation checkpoint — 2026-11-16 (ALA-LC Notes 8–9 scope reconciliation)

**Starting main:** `c22832f61e6fd4aa9365dc048935ea90eef34d81` (PR #232 documentation reconciliation merged).
**LOC primary source:** [ALA-LC Lao Romanization Table (2012)](https://www.loc.gov/catdir/cpso/romanization/lao.pdf), Notes 8–9.
**Note 8:** clarified as PARTIAL for the current architecture. The Lao-script phonetic UI preserves Lao digits as passthrough; it is not the ALA-LC Lao-source-to-Arabic-numeral romanization rule. The direct ALA-LC input mode consumes already-romanized Latin, so its Arabic digit passthrough does not establish Note 8 conformance. No runtime change is justified without an ALA-LC Lao-source romanizer path.
**Note 9:** remains PARTIAL / evidence-limited. The current parser is syllable/orthographic-unit oriented, not a Lao lexical segmenter. The LOC shortest standalone written-form rule, Pali/Sanskrit loanword handling, and original-language segmentation of other loanwords require a reviewed lexical source and language-specific boundary policy; none is inferred from whitespace or grapheme heuristics.
**Docs branch:** `docs/clarify-ala-lc-notes8-9-boundaries-20261116`; no runtime or mapping changes.

## Acceptance ledger update

| Workstream | Status | Acceptance / remaining evidence |
|---|---|---|
| ALA-LC Note 8 numeric romanization | PARTIAL / route not implemented | ALA-LC source-script romanizer must map Lao digits ໐–໙ to 0–9. Current phonetic source route intentionally preserves digits; direct Latin input is a different direction |
| ALA-LC Note 9 lexical word and loanword boundaries | PARTIAL / BLOCKED | Requires a rights-cleared Lao lexical source, documented shortest-standalone-form segmentation, explicit Pali/Sanskrit handling and original-language loanword boundary policy, with reviewed examples |
| ALA-LC Notes 6 and 10 automatic source segmentation | PARTIAL / fail-closed | Note 6 initial-ayn target remains unsupported; Note 10 automatic coda/onset source-role derivation remains unverified. The `ຄິຼສຕຽນ` browser test is unrelated mode-separation coverage; do not treat U+0EBC as the Note 10 example. |

---

# Historical checkpoint — 2026-11-16 (Lao-script input mode-separation guard; Note 10 attribution corrected below)

**Starting main:** `a009b5b69838cdf35ee159e328de3db01d458bb7`.
**Branch:** `test/ala-lc-note10-automatic-source-boundary-20261116`.
**PR [#231](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/231):** merged by squash as `e6b1d564a20b88945dc0277b8db38efcd5834c8e`; browser integration regression that rejects Lao-script input in the Latin direct-romanization mode; this is not the LOC Note 10 source example.
**Exact-head Verify #4323:** [run 43865438811 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43865438811); **post-merge main Verify #4324:** [run 43865719407 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43865719407). Both passed 350 Python, 201 Node and 29 Chromium tests, including the new real-browser case. IPA-gold schema validation, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks passed.
**Pages Deploy #104:** [run 43865719450 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43865719450) deployed commit `e6b1d564a20b88945dc0277b8db38efcd5834c8e`; built-site Chromium: 29 passed; deployed-service smoke test succeeded.
**Scope:** no runtime mapping or parser behavior changed. The browser route confirms that Latin direct-romanization mode rejects Lao-script input. This is a mode-separation guard, not a test of LOC Note 10 source parsing. The manually supplied Note 10 crosswalk fixture remains distinct from automatic source segmentation.

## Current task ledger update

| Workstream | Status | Evidence / acceptance |
|---|---|---|
| ALA-LC Note 10 supplied double-function roles | DONE_VERIFIED (engineering fixture only) | Existing positive/negative unit fixtures; roles are explicitly supplied |
| Automatic Lao segmentation for LOC Note 10 example | PARTIAL / fail-closed | PR #231 browser regression is mode-separation only and does not exercise LOC Note 10. Acceptance requires a reviewed source parser deriving the LOC coda/onset roles and exact lexical/syllable boundaries without manual injection, after specialist confirmation of the 2012 source form. |
| Full ALA-LC Note 10 conformance | PARTIAL | Automatic lexical segmentation and Note 9 word-boundary rules remain unverified |

## Commands and verification

- Local `git clone` was attempted but blocked because this execution environment could not resolve `github.com`; no local test result is claimed.
- GitHub Actions exact-head Verify #4323 / run 43865438811 and post-merge main Verify #4324 / run 43865719407 completed SUCCESS. Browser suite: 29 passed. Python: 350 passed. Node: 201 passed. Remaining workflow gates (IPA gold schema, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility, built-page/relative-assets) passed.
- PR #231 is merged and post-merge verification is complete. Pages #104 redeployed the same runtime with updated tests/docs; no runtime code changed.

---

# Latest continuation checkpoint — 2026-11-16 (ALA-LC Notes 6 and 10 merged and deployed)

**Starting main:** a888ae3df58badcf9380894cd72d12f4910d008b.  
**PR [#228](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/228):** merged by squash as 44b5fa2ebc4380bd9fa4b201e8c8eb52a7ccd900; tested head 03fe0bd6956376bf36c106abdfa7d3066f4ec3c6.  
**Runtime commit deployed by Pages #103:** 44b5fa2ebc4380bd9fa4b201e8c8eb52a7ccd900.  
**Exact-head Verify #4313:** [run 43849117284 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43849117284).  
**Post-merge main Verify #4314:** [run 43849485259 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43849485259). Both passed 350 Python, 201 Node and 28 Chromium tests with 0 failures, plus schema, repository/evidence, external-G2P, build, reproducibility and built-page checks.  
**Pages Deploy #103:** [run 43849485210 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43849485210) deployed the same runtime commit to https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/. The built-site Chromium suite passed 28 tests and the post-deployment smoke test fetched the public index, methodology page, app.js, data.js, engine.js and styles.css.  
**Open architecture PR:** #145 remains untouched; its neural-first proposal still conflicts with the deterministic-default contract and needs an owner decision.

## Work completed in this continuation

- Re-read the complete LOC ALA-LC 2012 table, Notes 6 and 10, the current romanization matrix, direct-input audit, canonical handoff, codebase map, glossary, project requirements and the full source-aware romanization parser/caller/tests.
- **Note 6:** added a distinct ALA-LC ʻ onset token and source crosswalk from initial Lao ອ. The parser now retains source onset/vowel/coda provenance and reports UNSUPPORTED_ALA_LC_INITIAL_AYN / PARTIAL because no Ukrainian target value is approved. Latin-only initial ayn remains withheld. The LOC medial-ອ vowel forms ǫ, ǭ, ưa, ư̄a remain unsupported; no target mapping was invented.
- **Note 10:** added a synthetic source-role crosswalk regression using the romanized example `khitsatān`. With source roles explicitly supplied, ສ is checked as coda t in one syllable and onset s in the next. A negative fixture proves that omitting the coda role withholds the whole romanized word. This verifies the existing position-sensitive crosswalk, not automatic source parsing of the LOC example.
- Updated the romanization matrix, direct-input audit, README and canonical handoff with the evidence boundary. No IPA, tone or lexical boundary was inferred.

## Acceptance ledger

| Workstream | Status | Evidence / remaining acceptance |
|---|---|---|
| ALA-LC Note 6 initial-ayn source recognition | DONE_VERIFIED (engineering trace only) | PR #228; source-aware marker retained as UNSUPPORTED_ALA_LC_INITIAL_AYN; Ukrainian target remains BLOCKED pending an explicit reviewed policy |
| ALA-LC Note 6 medial-ອ vowel forms | PARTIAL / fail-closed | ǫ, ǭ, ưa, ư̄a still lack a supported source-vowel and Ukrainian target adapter |
| ALA-LC Note 10 supplied double-function roles | DONE_VERIFIED (synthetic engineering crosswalk fixture only) | `khitsatān` fixture passes when source coda/onset roles are explicitly supplied; negative role-omission fixture withholds |
| Automatic Lao segmentation for LOC Note 10 example | PARTIAL | Must verify the upstream source parser derives the LOC syllable/lexical roles from the actual LOC Note 10 Lao form; the regression currently supplies roles explicitly. The `ຄິຼສຕຽນ` browser test is unrelated mode-separation coverage. |
| ALA-LC Note 9 lexical/loanword boundaries | PARTIAL | Lao lexical word segmentation, Pali/Sanskrit shortest-form rule and foreign-language loanword boundaries remain outside the syllable parser |
| Full ALA-LC conformance | PARTIAL | Other unsupported vowels, medial w, contextual ວ, lexical boundaries and specialist review remain open |
| Runtime deployment for PR #228 | DONE_VERIFIED | Pages #103 deployed the merged runtime SHA; built-site Chromium and post-deployment smoke checks passed |
| Independent adjudicated IPA gold | BLOCKED | 0 examples; rights-cleared expert annotation and independent adjudication required |
| Lao specialist review | BLOCKED | Qualified independent reviewer and documented decisions required |
| Lao-specific RTGS | BLOCKED | Authoritative complete Lao adaptation table and source-backed examples required |
| Accessibility/device QA | BLOCKED | Human screen-reader, keyboard-only and physical-device testing required |
| PR #145 | BLOCKED / owner decision | Neural-first CLI default conflicts with deterministic-default contract; do not merge blindly |

## Verification notes

The first test-only run #4301 intentionally exposed the Note 6 provenance gap. Subsequent intermediate runs #4302–#4308 still had one failing Note 6 diagnostic assertion while the synthetic Note 10 positive and negative crosswalk fixtures passed with manually supplied roles. The diagnostic was moved to the actual source-mismatch path and localized. Exact-head Verify #4313 and post-merge main Verify #4314 then passed 350 Python, 201 Node and 28 Chromium tests with 0 failures, plus IPA-gold schema validation, repository/evidence audit, external-G2P harness syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks. Pages Deploy #103 published the same runtime SHA and passed the 28-test built-site Chromium suite and its post-deployment curl smoke test.

**Readiness:** engineering-verified partial research prototype; not release-ready as a linguistically validated universal converter. The Note 6 target decision, automatic Note 10 source segmentation, Note 9 lexical boundaries, independent gold, specialist review, RTGS and manual accessibility/device QA remain open.

---

# Latest continuation checkpoint — 2026-11-16 (ALA-LC Note 4 regression batch)

**Starting main:** `3968987815ce9948e56989816d025db0b2eb9d74` (PR #222 merged).  
**PR [#223](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/223):** merged by squash as `05644cbece3395122c18fb390aceba80013104cb`.  
**Exact-head Verify #4291:** [run 43825286216 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43825286216).  
**Post-merge main Verify #4292:** [run 43825396272 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43825396272).  
**Runtime checkpoint:** `fe1c4a0b8966155b5f22e6cc58ebcb3a33d5bbf9`, deployed by Pages #102; this continuation changes tests and documentation only.  
**Branch:** `test/ala-lc-note4-context-regressions-20261116` (merged via PR #223).  
**PR #223 tested head:** `8ac337764d7415c499af854a4a60f42ec3bc2b1a`; merged main head: `05644cbece3395122c18fb390aceba80013104cb`.  

## Work in this continuation

- Re-read the current default-branch README, canonical handoff, ALA-LC direct-input audit, romanization matrix, syllable parser and its tests. The mainline was confirmed at PR #222 merge SHA `3968987815ce9948e56989816d025db0b2eb9d74`.
- Inspected the complete Library of Congress ALA-LC Lao 2012 PDF. Note 4 distinguishes initial `v`, medial `w` clusters before vowels, medial `ūa` before a final consonant, final `o` after a vowel, and additional `iú`, `īu`, `īeo` sequences.
- Added regression tests for `būak` with source vowel ID `UO` and final ກ; `nāo` with source vowel ID `AA` and final ວ; and fail-closed handling of `khwā` / `khwāng`. The intended scope is narrow: verify existing `ūa` and final-`o` behavior and prevent unsupported medial-`w` clusters from receiving a guessed result.
- Updated README, direct-input audit and romanization matrix to distinguish these supported contexts from the still-unsupported cluster forms. No phonological mapping, runtime code, model, generated data or Pages workflow was changed.

## Verification and disposition

PR #223 exact-head Verify #4291 / [run 43825286216](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43825286216) and post-merge main Verify #4292 / [run 43825396272](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43825396272) both passed: 350 Python, 195 Node and 28 Chromium tests; IPA-gold schema validation; repository/evidence audit; external-G2P harness syntax/CLI; build; generated-data reproducibility; and built-page/relative-asset checks. PR #223 merged by squash as `05644cbece3395122c18fb390aceba80013104cb`.

The LOC source supports the orthographic romanization conditions, not the project's Ukrainian target adaptation. No Ukrainian output for medial `w` clusters was inferred. The independent adjudicated IPA gold corpus remains 0; specialist review remains outstanding.

**Current acceptance ledger:**

| Workstream | Status | Acceptance / remaining evidence |
|---|---|---|
| Deterministic GitHub Pages IPA-first shell | DONE_VERIFIED (runtime checkpoint) | Pages #102 deployed `fe1c4a0`; no runtime change in this branch |
| ALA-LC Note 4 `ūa` and final-`o` regression coverage | DONE_VERIFIED (engineering tests only) | PR #223; exact-head Verify #4291 and post-merge Verify #4292 passed; direct-only ambiguous strings remain PARTIAL |
| ALA-LC medial-`w` cluster adaptation | BLOCKED / evidence-limited | Explicit Ukrainian cluster target policy, representative source-aware fixtures and Lao-specialist review |
| Remaining ALA-LC Notes 1–10 and broader corpus | PARTIAL | Contextual forms, loanword/word-boundary cases and representative reviewed corpus incomplete |
| Seven uncovered CLDR source vowel IDs | PARTIAL | Source-attested exact crosswalk and target decision required |
| Independent adjudicated IPA gold | BLOCKED | 0 examples; rights-cleared expert annotation and independent adjudication required |
| Lao specialist review | BLOCKED | Qualified independent reviewer and documented decisions required |
| Lao-specific RTGS | BLOCKED | Authoritative complete Lao adaptation table and source-backed examples required |
| Accessibility/device QA | BLOCKED | Human screen-reader, keyboard-only and physical-device testing required |
| PR #145 | BLOCKED / owner decision | Neural-first CLI default conflicts with deterministic-default contract; do not merge blindly |

**Readiness:** engineering-verified partial research prototype; not release-ready as a universal Lao romanization-to-Ukrainian converter.

---

# Latest continuation checkpoint — 2026-11-15 (PR #212 merged; current repository state reconciled)

**Starting main:** `5c932055b81a76c8bf67f6c77818f9e28f59975e` (PR #211 merged).  
**PR [#212](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/212):** merged by squash as `2ed3b25ef8d62d511ddc46f7f087ba3c3d3133bd`; documentation-only.  
**Exact-head Verify #4224:** [run 43744712602 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43744712602).  
**Post-merge main Verify #4225:** [run 43744818594 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43744818594).  
**Latest runtime Pages deployment:** #99 / [run 43726042017 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43726042017), deployed from `6bca3d2b899ebdffde02e1b4aa2454f3df1dc06e`. PR #212 changed no runtime assets.  
**Only open PR:** [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145), neural-first CLI/Python proposal; 24 commits ahead / 338 behind / 13 files against this main, merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`; GitHub marks it non-mergeable. Keep it open and unmerged pending explicit owner architecture approval.  
**Branch inventory at this checkpoint:** 78 refs including main (77 non-main); a follow-up pagination query returned no further refs. Current graph classification: **75 diverged, 2 behind-only, 0 ahead-only, 0 identical**. Behind-only: `feature/meta-hybrid-v3-multiengine-20261110` (121 behind) and `research/written-evidence-phonology-2026-11-09` (244 behind). Full semantic review of historical file deltas remains PARTIAL; no branch was deleted or force-updated. The new checkpoint branch created for this handoff is outside the 78-ref base snapshot.

## PR #212 outcomes

- PR #212 synchronized README, canonical handoff and current branch audit with the verified PR #211 mainline and LDC source status.
- LDC IARPA Babel Lao `LDC2017S08` remains a licensed contextual-audio lead: approximately 207 hours of Vientiane-region conversational/scripted speech with orthographic transcripts. Public samples show Lao-script transcripts and ABH romanization, not per-utterance X-SAMPA. Signed agreement, fee, organization eligibility and package-level annotation fields remain unverified. No dataset files were imported.
- The existing `SRC-LDC-BABEL-LAO-2017` registry record was expanded, not duplicated. The gold collection playbook records the license conditions and explicit non-gold status.
- PR #212 was documentation-only; no runtime, mapping, generated-data or model assets changed. The independent adjudicated IPA gold corpus remains 0.

## Current task ledger

| Workstream | Status | Acceptance / remaining evidence |
|---|---|---|
| BGN/PCGN-derived CLDR direct romanization route | DONE_VERIFIED for bounded implemented subset | Exact-head and post-merge engineering CI; unsupported forms remain visibly partial |
| ALA-LC 2012 direct route | PARTIAL | PRs #173/#176/#182/#192 and regression CI; contextual forms and reviewed representative corpus incomplete |
| Unknown explicit profile fail-closed behavior | DONE_VERIFIED | PR #192 and regression tests |
| LDC Babel Lao audio (LDC2017S08) | BLOCKED / licensed lead only | ~207h Vientiane-region audio; signed agreement, fee, project eligibility and package-level X-SAMPA availability unverified; no redistribution |
| Independent adjudicated IPA gold | BLOCKED | 0 examples; requires rights-cleared expert annotation and independent adjudication |
| Lao specialist review and pilot recruitment | BLOCKED | Qualified annotators/adjudicator, approved Vientiane convention sheet and blind dry-run absent |
| Common Voice Lao audio | PARTIAL / research lead only | 193 validated scripted clips; dialect/citation-form suitability unproven; no Spontaneous Speech 5.0 Lao entry found |
| Lao-specific RTGS profile | BLOCKED | Authoritative normative Lao adaptation table and source-backed examples required |
| Full automatic profile selection | PARTIAL | Representative reviewed mixed-profile corpus required |
| Historical branch reconciliation | PARTIAL | 77 non-main refs graph-compared; full source/test semantic review incomplete |
| Physical-device and screen-reader QA | BLOCKED | Human testing on real devices and assistive technologies required |
| PR #145 neural-first CLI/Python default | BLOCKED | Owner architecture decision and normative spec/test reconciliation required |

## Verification and readiness

PR #212 exact-head Verify #4224 and post-merge main Verify #4225 both passed: IPA-gold structure validation, repository data/evidence audit, Python tests, external-G2P harness syntax/CLI checks, locked browser dependency installation, browser engine tests, canonical browser-data regeneration/reproducibility, Chromium UI tests and built-page/relative-asset checks. This is engineering verification, not independent linguistic validation.

**Readiness:** engineering-verified partial research prototype; not release-ready as a universal Lao romanization-to-Ukrainian converter.

---

# Latest continuation checkpoint — 2026-11-15 (PR #200 merged; post-merge verification complete)

**Starting main for this checkpoint:** `7ca8d4ec9e421ac3f845b035f1d1c5afd7249a92`.  
**PR #200 merge / main after merge:** `b1d2af1ac0cf2cd848b0967506bc8da13b925d08`.  
**PR [#200](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/200):** documentation-only; it records the Lao draft chronology and clarifies the UNGEGN approval-status taxonomy in the romanization matrix, canonical handoff and branch audit.  
**Exact-head Verify #4182:** [run 43733010873 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43733010873).  
**Post-merge main Verify #4183:** [run 43733109761 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43733109761).  
No runtime, mapping, generated-data, model or deployment change was made; last recorded runtime Pages deployment remains #99 / [run 43726042017 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43726042017).

## Research status clarified

The Lao draft is a continuing process documented by WGRS from 2016 onward. The 2018 review identified technical issues in the draft; WGRS reports in 2019 and 2021 record further recommendations and Lao-government consideration; the 2023 session records draft Toponymic Guidelines and ministry feedback; the 2025 report says the draft was being finalised as of July 2024, with hoped-for UNGEGN plenary consideration in 2027. The current UNGEGN index lists Lao under “Other languages/scripts”, not among 30 UN-recommended systems. Its linked 2013 Lao status paper explicitly says no national Lao system and no UN-conference-approved system existed at that time, and describes BGN/PCGN 1966. Formal UN approval requires review, plenary endorsement and ECOSOC adoption. BGN/PCGN-derived CLDR therefore remains provisional; the Lao draft remains unimplemented pending authoritative current source material and evidence of adoption.

## Verification

Both exact-head and post-merge runs passed:
- independent IPA gold corpus structure validation;
- repository data/evidence audit;
- Python tests;
- external-G2P harness syntax and CLI validation;
- locked browser dependency installation;
- browser engine tests;
- canonical browser-data build/regeneration and reproducibility;
- real Chromium UI tests;
- built-page and relative-asset checks.

The independent adjudicated IPA gold corpus remains empty (0 examples). Passing schema and engineering checks is not linguistic validation.

## Current repository status

- Current main at this checkpoint: `b1d2af1ac0cf2cd848b0967506bc8da13b925d08`.
- Branch inventory immediately before this handoff refresh: 66 refs including main. Historical file-level reconciliation remains PARTIAL; no branches were deleted or force-updated.
- Only open PR: [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145), GitHub non-mergeable, 24 ahead / 326 behind / 13 files against main, merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`. Its neural-first CLI/Python default remains an owner-level architecture decision; leave open and unmerged pending explicit specification approval.
- Remaining blockers: independent rights-cleared adjudicated Lao IPA gold; Lao-specialist review; authoritative current Lao draft table and adoption evidence; exact Lao-specific RTGS table; full contextual ALA-LC and broad automatic-profile accuracy corpus; manual device/screen-reader QA; full historical branch file-level reconciliation.

**Readiness:** engineering-verified partial research prototype; not release-ready as a universal Lao romanization-to-Ukrainian converter.

---

# Latest continuation checkpoint — 2026-11-15 (PR #199 merged; post-merge verification complete)

**Current `main`:** `7ca8d4ec9e421ac3f845b035f1d1c5afd7249a92`. PR [#199](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/199) merged by squash as this commit. Exact-head Verify #4178 / [run 43731179424 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43731179424); post-merge main Verify #4179 / [run 43732731628 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43732731628). PR #199 and PR #198 were documentation-only; no runtime, generated-data, model or Pages deployment change was made.

## Research updates now on main

- **UNGEGN 2025:** the WGRS report records a draft Lao Romanization System prepared by the National Geographic Department of Lao PDR, recommendations from WGRS, and draft toponymy guidelines being finalised as of July 2024. A hoped-for 2027 submission is not adoption or UN endorsement. BGN/PCGN-derived CLDR remains provisional.
- **CrossAsia DLLM:** documented as a separate collection-specific catalogue convention and research candidate only, not a national standard or generic RTGS profile. Reuse rights for its published table remain undetermined; no runtime profile or mappings were added.

## Additional UNGEGN source-chain clarification

The UNGEGN record is a continuing draft process (WGRS records in 2016, 2018, 2019, 2021, 2023 and 2025), not a system newly created in 2025. The current UNGEGN index places Lao under “Other languages/scripts”, not among its 30 UN-recommended systems. The linked Lao status paper (Version 4.0, September 2013) explicitly says no Lao system had been approved at UN conferences and no national system existed at that time; it describes BGN/PCGN 1966. The formal UN process requires review, plenary endorsement and ECOSOC adoption. The matrix now records this distinction and the historical technical issues in the draft. Sources include the [2013 Lao status paper](https://unstats.un.org/unsd/ungegn/working_groups/wg5/documents/wgrr4lao.pdf), [2018 WGRS report](https://arhiiv.eki.ee/wgrs/wgr18rep.htm), [2025 WGRS report](https://unstats.un.org/unsd/ungegn/sessions/4th_session_2025/documents/GEGN.2_2025_26_CRP26_item5c.pdf), [UNGEGN index](https://unstats.un.org/unsd/ungegn/romanization/) and [approval process](https://unstats.un.org/unsd/ungegn/meetings/Bureau_Divisions/documents/UNGEGN_WGRS_Approval_process-WG_Reviewed_28_May_26.pdf).

## Verification — DONE_VERIFIED for PR #199 and post-merge main

Both exact-head Verify #4178 and post-merge Verify #4179 passed: independent IPA gold corpus structure validation, repository data/evidence audit, Python tests, external-G2P harness syntax/CLI validation, locked browser dependency installation, browser engine tests, canonical browser data build/regeneration, generated-data reproducibility, real Chromium UI tests, and built-page/relative-asset checks. The IPA gold corpus is still empty (0 independently adjudicated examples); schema validation is not linguistic accuracy validation.

## Current PR and branch state

- Fresh branch search: **66 refs including `main`** (65 non-main refs), including the new continuation branch created for this checkpoint. No branch was deleted or force-updated. Full historical branch file-level reconciliation remains PARTIAL.
- Open PR search: only [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145). Current compare against main: **24 ahead / 325 behind / 13 changed files**, merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`; GitHub reports it non-mergeable. Its neural-first CLI/Python defaults and target-adaptation opt-in remain an owner-level architecture decision. Keep it open and unmerged; do not port its behavioral changes without an approved specification change.
- Last recorded runtime Pages deployment remains #99 / [run 43726042017 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43726042017); the two recent merged PRs changed documentation only.

## Current task ledger

| Task | Status | Evidence / acceptance |
|---|---|---|
| Direct BGN/PCGN-derived CLDR romanization input | DONE_VERIFIED | Exact-head and post-merge CI; bounded parser and browser workflow tests |
| Bounded ALA-LC 2012 direct-input subset | DONE_VERIFIED | LOC-derived implemented subset and profile-specific regression tests |
| Unknown explicit profile fail-closed behavior | DONE_VERIFIED | PR #192 merged; unsupported values preserve input and return PARTIAL |
| UNGEGN 2025 draft-status research | DONE_VERIFIED | PR #199 merged; primary WGRS report recorded |
| DLLM convention classification | DONE_VERIFIED as research-only finding | PR #198 merged; profile remains NOT SUPPORTED pending table verification, rights and specialist review |
| Full contextual ALA-LC and automatic-profile accuracy | PARTIAL | Contextual forms and representative reviewed corpus still incomplete |
| Lao-specific RTGS profile | BLOCKED | Exact normative Lao adaptation table and reviewed examples required |
| Independent adjudicated IPA gold | BLOCKED | Rights-cleared expert-annotated and adjudicated examples required; current corpus has 0 |
| PR #145 neural-first CLI/Python default | BLOCKED | Explicit owner architecture decision and normative spec/test reconciliation required |
| Full historical branch file-level reconciliation | PARTIAL | 65 non-main refs; all historical deltas not independently inspected |
| Manual physical-device and screen-reader QA | BLOCKED | Requires human review on actual devices and assistive technology |

**Readiness:** engineering-verified partial research prototype; not release-ready as a universal Lao romanization-to-Ukrainian converter. CI proves engineering/build integrity for covered cases, not linguistic completeness or accuracy. Do not invent mappings, infer pronunciation from romanization, or promote unsupported profiles.

---

# Latest continuation checkpoint — 2026-11-15 (PR #198 merged; UNGEGN 2025 Lao update)

**Current `main`:** `694d00d8696f5830c23052a49bde4dd0ebb7da6b`. PR [#198](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/198) merged by squash; exact-head Verify #4175 / [run 43730927271 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43730927271). PR #198 was documentation-only; post-merge main Verify #4176 is still running at this checkpoint.

## Research update: government-led Lao romanization draft

The UNGEGN WGRS 2025 report states it was invited to review a draft Lao Romanization System prepared by the National Geographic Department of Lao PDR and made recommendations. As of July 2024, Lao PDR was finalising a draft toponymy-guidelines document; WGRS hoped the system would be submitted for consideration at the 2027 UNGEGN session. This confirms active draft development, not adoption or UN endorsement. Keep BGN/PCGN-derived CLDR labelled provisional and revisit the source when a newer submission/decision appears.

Source: [UNGEGN WGRS GEGN.2/2025/26/CRP.26](https://unstats.un.org/unsd/ungegn/sessions/4th_session_2025/documents/GEGN.2_2025_26_CRP26_item5c.pdf).

PR #198 also records CrossAsia DLLM as a separate research-only catalogue convention; it is not a generic RTGS profile and is not implemented. Reuse rights for its table remain undetermined.

---

# Latest continuation checkpoint — 2026-11-15 (PR #197 merged; DLLM profile research)

**Current `main` after PR #197:** `2ba98607990f9301cae0acc8c941d00099417525`. PR [#197](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/197) merged by squash. Exact-head Verify #4173 / [run 43730618795 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43730618795). Documentation-only; no runtime, data, model or deployment change.

## New research finding: DLLM collection romanisation

CrossAsia's Digital Library of Lao Manuscripts documents a catalogue-specific convention closely based on revised Thai RTGS for Central Thai, with Lao-specific initial `v` for ວ, `ny` for ຍ [ɲ], and `c` for ຈ [tɕ]. It is broad/phonetic and omits vowel length and tone. This is a distinct collection convention, not a Lao national standard or generic RTGS-for-Lao. CrossAsia's published table has no explicit open-data licence identified; do not copy it into runtime data pending a reuse determination.

**Status:** research candidate only / NOT SUPPORTED. A future separate `dllm` profile needs a fully checked table, rights review, explicit Ukrainian target decisions, source-backed fixtures and Lao-specialist review. Do not merge it into BGN/PCGN or ALA-LC, and do not auto-detect it. The generic RTGS task remains BLOCKED.

Sources: [CrossAsia DLLM description](https://digital.crossasia.org/digital-library-of-lao-manuscripts-about-dllm-collection/?lang=en); [DLLM table PDF](https://digital.crossasia.org/wp-content/uploads/2021/10/DLLM_laoromanisation.pdf); [LDC Lao LSPD](https://catalog.ldc.upenn.edu/docs/LDC2017S08/LSP_203_final.pdf).

## Current state

- PR #197 Verify #4173 passed; current main is `2ba98607990f9301cae0acc8c941d00099417525`.
- Direct romanization runtime remains unchanged: BGN/PCGN-derived CLDR plus bounded ALA-LC 2012 subset. Unknown profiles fail closed.
- PR #145 remains open pending owner-level architecture decision on neural-first CLI/Python behavior.
- Independent adjudicated IPA gold corpus remains 0 examples. Repository remains an engineering-verified partial research prototype, not a linguistically validated universal converter.

---

# Latest continuation checkpoint — 2026-11-15 (PR #195 merged; current-main verification complete)

**Starting main for PR #195:**  b2365a3ab1e5e6aaac5258cc1d976476a2836705.  
**PR #195 merge / current main:** 7dcc65e594768c64f900586245b9f740bf3feda7.  
**PR #195:** [docs: finalize PR 194 current-main checkpoint](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/195) — merged, documentation-only.  
**Exact-head Verify #4170:** [run 43727259454 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43727259454).  
**Post-merge runtime deployment:** no new Pages deployment; PR #195 changed documentation only. Last recorded runtime deployment remains Pages #99 / [run 43726042017 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43726042017).

## Current PR and implementation state

The only open PR remains [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145). Current compare against feat/mekongphon-first-stage: **24 commits ahead / 321 behind / 13 changed files**, merge base c0d7218da907dbe0bae6cadb42824ca0cd09b83a. Its neural-first CLI/Python default and target-adaptation opt-in remain an owner-level architecture decision; do not merge it automatically. The typed stage-one IPA API exists on main, but that does not mean the PR's remaining CLI/default changes are already present.

PR #192's unknown-profile fail-closed behavior is already implemented and verified. Do not repeat that change: explicit values outside auto, bgn-pcgn, and ala-lc return PARTIAL / UNSUPPORTED_PROFILE and preserve the original input visibly. Omitted/null profile continues automatic detection.

## Branch inventory freshness

A fresh branch search returns **61 refs including main**. The previous commit-graph classification (58 divergent / 2 behind-only / 0 ahead-only / 0 identical) belongs to the earlier 60-ref snapshot and must not be presented as a current classification. A full 60-branch comparison was attempted in this continuation but did not complete within the connector's per-turn tool-call limit. The inventory count is current; the complete classification is therefore PARTIAL until re-run in smaller batches. No branch was deleted or force-updated.

## Verification of PR #195

- Exact-head Verify #4170 / [run 43727259454 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43727259454).
- Completed steps: IPA-gold schema validation, repository data/evidence audit, Python tests, external-G2P harness syntax/CLI, locked browser-test dependency install, Node/browser-engine tests, static build, generated-data reproducibility, Chromium UI tests, and built-page/relative-asset checks.
- PR #195 changed only the canonical handoff and branch-consolidation audit. No runtime code, generated data, model assets, deployment workflow or Pages artifact changed.
- No local test execution is claimed.

## Romanization research checkpoint

The direct-input route remains a bounded BGN/PCGN-derived CLDR profile plus a bounded ALA-LC 2012 subset. The authoritative LOC 2012 table explicitly distinguishes medial ວ as w before a vowel, ūa before a final consonant, and o after a vowel in final position; it also defines iu, īu, and īeo cases. These are already enumerated as unsupported/withheld in the direct-input audit and matrix. Do not promote them to supported without an explicit Ukrainian target decision and source-aware fixtures. LOC notes also state that romanization word segmentation differs from Lao script spacing and that tone marks are not romanized; a bare romanized string cannot restore that missing information.

Primary source: [Library of Congress, ALA-LC Lao Romanization Table (2012), pp. 1–3](https://www.loc.gov/catdir/cpso/romanization/lao.pdf). Its table and Notes 2–10 support the current evidence boundary; no new Ukrainian correspondence is inferred from the source alone.

## Readiness

Engineering-verified partial research prototype; not a linguistically validated universal converter. Independent adjudicated IPA gold remains 0 examples. Full contextual ALA-LC, automatic-profile accuracy, RTGS, informal variants, full historical branch file-level reconciliation, and manual device/accessibility QA remain incomplete or blocked.

---


# Latest continuation checkpoint — 2026-11-15 (PR #189 merged; post-merge verification complete)

**Starting `main`:** `0b48ab191a9bd6b5a85a104bc8b2aba6e4543c37`  
**PR #189 merge / current `main` at this checkpoint:** `66a744f43fb31dac1d7869f6e661acc1a8bb5c70`  
**PR #189:** [docs: reconcile PR 187 with current main](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/189) — merged, documentation-only.  
**Exact-head Verify #4148:** [run 43724372116 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43724372116).  
**Post-merge main Verify #4149:** [run 43724471274 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43724471274).  
No runtime, generated-data or Pages deployment change was made by PR #189; the last verified runtime deployment remains Pages #98 / [run 43722677302 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43722677302).


**Branch inventory at this checkpoint:** GitHub search returned 56 refs including `main`. All 55 non-main refs were compared with `main`: 52 diverged, 2 were behind-only, and 1 was ahead-only (the open PR #190 documentation branch). This is a metadata comparison, not proof that every historical diff has been reviewed. Three romanization branches were inspected at file level and found to be superseded; the broader historical branch reconciliation remains PARTIAL.

## Current repository and PR state

A fresh open-PR search returns only [PR #145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145). Comparing current `main` with `feat/mekongphon-first-stage` reports **24 commits ahead / 315 behind / 13 changed files**, with merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`. The typed stage-one IPA API already exists on `main`; the unresolved delta is the neural-first CLI/Python default and target-adaptation opt-in. Keep #145 open and untouched pending an owner-level architecture decision.

PR #188 is closed unmerged as a superseded documentation checkpoint. PRs #181, #183, #185 and #186 also remain closed unmerged as previously reconciled duplicates. PR #187 and PR #189 are merged. Historical branches are preserved; no branch was deleted or force-updated.

## Current task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| Direct BGN/PCGN-derived CLDR romanization input | DONE_VERIFIED | PR #172 merged; exact-head verification passed |
| Bounded ALA-LC 2012 subset | DONE_VERIFIED | PR #173 plus PR #182 source-aware profile crosswalk; LOC-backed regressions and Verify #4128 passed |
| Fail-closed guard for enumerated unsupported ALA-LC forms | DONE_VERIFIED | PR #176 merged; exact-head and main verification passed |
| Profile-specific ALA-LC source crosswalk for LOC Notes 1, 2 and 4 | DONE_VERIFIED | PR #182 merged; Verify #4128/#4131 and Pages #98 passed |
| PR #184 documentation reconciliation | DONE_VERIFIED | Exact-head Verify #4137 and post-merge Verify #4138 passed |
| PR #187 current-main reconciliation | DONE_VERIFIED | Exact-head Verify #4145 passed |
| PR #189 post-PR-187 reconciliation | DONE_VERIFIED | Exact-head Verify #4148 and post-merge Verify #4149 passed |
| Full contextual ALA-LC conformance | PARTIAL | Initial `ʻ`, medial `w` clusters, contextual `ວ`, unsupported vowels, loanword and word-boundary handling remain incomplete |
| Automatic profile detection | PARTIAL | Heuristic fixtures exist; broad real-world false-positive/negative corpus absent |
| RTGS-for-Lao | BLOCKED | No complete normative Lao-specific adaptation table and reviewed examples |
| Informal/French-style/karaoke mixed romanization | DEFERRED | Define scope and source-backed sample corpus first |
| Independent phonetic accuracy validation | BLOCKED | Rights-cleared, expert-adjudicated IPA gold corpus remains empty (0 examples) |
| Physical-device and assistive-technology QA | BLOCKED | Requires human review on actual devices and screen readers |
| PR #145 neural-first CLI default | BLOCKED | Explicit architecture decision required; stage-one API already exists on main |

## Next safe work

Continue only with source-backed structural analysis and regression coverage that does not invent Ukrainian target values. Do not promote unsupported ALA-LC forms, create an RTGS profile, or claim phonetic accuracy without the missing evidence. The repository remains an engineering-verified partial research prototype, not a linguistically validated universal converter.

---

# Latest continuation checkpoint — 2026-11-15 (PR #187 merged; current-main reconciliation)

**Starting `main`:** `ecc997d356d206640862097d0bff6e7da3c484e3`  
**Current `main`:** `0b48ab191a9bd6b5a85a104bc8b2aba6e4543c37`  
**PR #187:** [docs: finalize ALA-LC handoff and branch reconciliation](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/187) — merged as `0b48ab191a9bd6b5a85a104bc8b2aba6e4543c37`; documentation-only.  
**Exact-head Verify #4145:** [run 43723365644 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43723365644). No separate post-merge main Verify run is recorded for this documentation-only merge. Runtime and Pages deployment are unchanged; the last verified runtime deployment remains Pages #98 / [run 43722677302 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43722677302).

## Current repository and PR state

A fresh open-PR search returns only [PR #145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145). Comparing current `main` with `feat/mekongphon-first-stage` reports **24 commits ahead / 314 behind / 13 changed files**, with merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`. The typed stage-one IPA API already exists on `main`; the material unresolved change is the neural-first CLI/Python default and target-adaptation opt-in. Keep #145 open and untouched pending the owner-level architecture decision.

PR #188 is closed unmerged as a superseded documentation checkpoint. PRs #181, #183, #185 and #186 also remain closed unmerged as previously reconciled duplicates. PR #187 is merged. Historical branches are preserved; no branch was deleted or force-updated.

## Current task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| Direct BGN/PCGN-derived CLDR romanization input | DONE_VERIFIED | PR #172 merged; exact-head verification passed |
| Bounded ALA-LC 2012 subset | DONE_VERIFIED | PR #173 plus PR #182 source-aware profile crosswalk; LOC-backed regressions and Verify #4128 passed |
| Fail-closed guard for enumerated unsupported ALA-LC forms | DONE_VERIFIED | PR #176 merged; exact-head and main verification passed |
| Profile-specific ALA-LC source crosswalk for LOC Notes 1, 2 and 4 | DONE_VERIFIED | PR #182 merged; Verify #4128/#4131 and Pages #98 passed |
| PR #184 documentation reconciliation | DONE_VERIFIED | Exact-head Verify #4137 and post-merge Verify #4138 passed |
| PR #187 final documentation checkpoint | DONE_VERIFIED | Exact-head Verify #4145 passed; no post-merge Verify or new Pages deployment claimed |
| Full contextual ALA-LC conformance | PARTIAL | Initial `ʻ`, medial `w` clusters, contextual `ວ`, unsupported vowels, loanword and word-boundary handling remain incomplete |
| Automatic profile detection | PARTIAL | Heuristic fixtures exist; broad real-world false-positive/negative corpus absent |
| RTGS-for-Lao | BLOCKED | No complete normative Lao-specific adaptation table and reviewed examples |
| Informal/French-style/karaoke mixed romanization | DEFERRED | Define scope and source-backed sample corpus first |
| Independent phonetic accuracy validation | BLOCKED | Rights-cleared, expert-adjudicated IPA gold corpus remains empty (0 examples) |
| Physical-device and assistive-technology QA | BLOCKED | Requires human review on actual devices and screen readers |
| PR #145 neural-first CLI default | BLOCKED | Explicit architecture decision required; stage-one API already exists on main |

## Next safe work

Continue only with source-backed structural analysis and regression coverage that does not invent Ukrainian target values. Do not promote unsupported ALA-LC forms, create an RTGS profile, or claim phonetic accuracy without the missing evidence. The repository remains an engineering-verified partial research prototype, not a linguistically validated universal converter.

---

# Latest continuation checkpoint — 2026-11-15 (PR #184 merged)

**Starting `main`:** `72e9677b0dd4fc863c90d4cec773731fb451109a`  
**PR #184 merge / current `main` at checkpoint:** `ecc997d356d206640862097d0bff6e7da3c484e3`  
**PR #184:** [docs: checkpoint merged ALA-LC crosswalk and deployment](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/184) — merged, documentation-only.  
**Exact-head Verify #4137:** [run 43722921838 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43722921838).  
**Post-merge main Verify #4138:** [run 43723008453 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43723008453).  
**PR #182 runtime deployment:** Pages deployment #98 / [run 43722677302 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43722677302), including the live smoke test. PR #184 changed documentation only and required no new Pages deployment.

## Current repository and PR state

The default branch at this checkpoint is `main` at `ecc997d356d206640862097d0bff6e7da3c484e3`. The only open PR is [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145), BLOCKED pending an owner-level architecture decision on the neural-first CLI/Python default. A fresh compare against current main reports 24 commits ahead and 313 behind, with 13 changed files; the typed stage-one IPA API already exists on main. Leave #145 open and untouched.

PR #181, #183, #185 and #186 were closed unmerged as superseded duplicate attempts; no unique implementation or evidence was lost. PR #182 contains the runtime implementation; PR #184 consolidates the README, romanization matrix, master handoff and current audit with post-merge evidence.

## Current task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| Direct BGN/PCGN-derived CLDR romanization input | DONE_VERIFIED | PR #172 merged; exact-head verification passed |
| Bounded ALA-LC 2012 subset | DONE_VERIFIED | PR #173 plus PR #182 source-aware profile crosswalk; LOC-backed regression suite and Verify #4128 passed |
| Fail-closed guard for enumerated unsupported ALA-LC forms | DONE_VERIFIED | PR #176 merged; exact-head and main verification passed |
| Profile-specific ALA-LC source crosswalk for LOC Notes 1, 2 and 4 | DONE_VERIFIED | PR #182 merged; exact-head Verify #4128, post-merge Verify #4131 and Pages #98 deployment/smoke passed |
| README, master handoff and current audit reconciliation | DONE_VERIFIED | PR #184 merged; exact-head Verify #4137 and post-merge Verify #4138 passed |
| Full contextual ALA-LC conformance | PARTIAL | Initial `ʻ`, medial `w` clusters, contextual `ວ`, unsupported vowels, loanword and word-boundary handling remain incomplete |
| Automatic profile detection | PARTIAL | Heuristic fixtures exist; broad real-world false-positive/negative corpus absent |
| RTGS-for-Lao | BLOCKED | No complete normative Lao-specific adaptation table and reviewed examples |
| Informal/French-style/karaoke mixed romanization | DEFERRED | Define scope and source-backed sample corpus first |
| Independent phonetic accuracy validation | BLOCKED | Rights-cleared, expert-adjudicated IPA gold corpus remains empty (0 examples) |
| Physical-device and assistive-technology QA | BLOCKED | Requires human review on actual devices and screen readers |
| PR #145 neural-first CLI default | BLOCKED | Explicit architecture decision required; stage-one API already exists on main |

## PR #182 implementation and evidence

The LOC ALA-LC 2012 table differs from BGN/CLDR in both initial and final positions. The browser adapter now uses profile-specific source crosswalks:
- initial `ຊ` → `s` and `ຍ` → `ny`;
- final values include `ດ` → `t`, `ບ` → `p`, `ຣ/ລ` → `n`, and final `ວ` → `o`;
- final `ຍ` is checked as the closing `i` of the `ai`/`āi` diphthong (Note 2), not as a consonant coda;
- BGN/CLDR crosswalk behavior remains unchanged.

Primary evidence: [Library of Congress, ALA-LC Lao Romanization Table (2012), pp. 1–3, Notes 1, 2 and 4](https://www.loc.gov/catdir/cpso/romanization/lao.pdf). The implementation does not claim full ALA-LC conformance or infer unsupported Ukrainian values.

## Verification

- Exact-head Verify #4128 / run 43722541781 passed: 350 Python, 188 Node/browser-engine and 28 Chromium tests; IPA-gold schema, repository data/evidence audit, external-G2P syntax/CLI, locked install, static build, generated-data reproducibility and built-page/asset checks passed.
- Post-merge Verify #4131 / run 43722677303 passed on current runtime main: 350 Python, 188 Node/browser-engine and 28 Chromium tests.
- Pages deployment #98 / run 43722677302 passed: static artifact built, deployed, and live smoke-tested. The smoke test fetched both public pages and required JS/CSS/data assets.
- PR #184 exact-head Verify #4137 / run 43722921838 and post-merge Verify #4138 / run 43723008453 both passed all workflow steps, including data/schema audits, Python, Node, Chromium, build, generated-data reproducibility and built-page checks.
- Initial Verify #4126 / run 43722473630 failed four new tests because the selected profile was not passed into segmentation-time source validation. The missing argument was corrected; exact-head Verify #4128 and post-merge Verify #4131 passed.
- Local tests were not run; no local result is claimed. No release tag was published.

## Next safe work

Keep full contextual ALA-LC conformance PARTIAL until initial `ʻ`, medial `w` clusters, unsupported vowels, contextual `ວ`, loanword and word-boundary behavior receive source-backed parsing and reviewed target decisions. Keep RTGS and independent IPA gold blocked by missing normative/adjudicated evidence. Leave PR #145 untouched pending the explicit architecture decision. Repository readiness remains an engineering-verified partial research prototype, not a linguistically validated universal converter.

---

# Latest continuation checkpoint — 2026-11-15 (PR #182 merged and deployed)

**Starting `main`:** `75d049c9bb4fbc040bbc77466ec0426c7312e95c`  
**PR #182 merge / current `main`:** `72e9677b0dd4fc863c90d4cec773731fb451109a`  
**PR #182:** [fix: align ALA-LC final crosswalk with LOC notes 2 and 4](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/182) — merged.  
**Exact-head Verify #4128:** [run 43722541781 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43722541781) on `9779b0ee05c8be3de2c3da7c18f8e0b453181d66`.  
**Post-merge main Verify #4131:** [run 43722677303 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43722677303) on `72e9677b0dd4fc863c90d4cec773731fb451109a`.  
**Pages deployment #98:** [run 43722677302 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43722677302); build, deployment and deployed-site smoke test passed.  
**Superseded PR #181:** closed unmerged; no code was merged from it. PR #182 was recreated from current main and merged.

## Current repository and PR state

The canonical branch is `main` at `72e9677b0dd4fc863c90d4cec773731fb451109a`. The only open implementation PR is [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145), still BLOCKED pending an owner-level architecture decision on the neural-first CLI/Python default. This documentation checkpoint consolidates the matrix, README, handoff and audit updates; the duplicate checkpoint PR #183 is being superseded. It remains 24 commits ahead and 310 behind current main; the typed stage-one IPA API already exists on main. Leave #145 open and untouched.

## Current task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| Direct BGN/PCGN-derived CLDR romanization input | DONE_VERIFIED | PR #172 merged; exact-head verification passed |
| Bounded ALA-LC 2012 subset | DONE_VERIFIED | PR #173 merged; LOC-derived supported forms and exact-main CI |
| Fail-closed guard for enumerated unsupported ALA-LC forms | DONE_VERIFIED | PR #176 merged; exact-head and main verification passed |
| Profile-specific ALA-LC source crosswalk for LOC Notes 1, 2 and 4 | DONE_VERIFIED | PR #182 merged; exact-head Verify #4128 and post-merge Verify #4131 passed; Pages #98 deployed and smoke-tested |\n| Romanization matrix and canonical handoff/audit reconciliation | DONE_VERIFIED | This PR records the supported subset, remaining PARTIAL boundary, merged SHA, CI and deployment evidence |
| Full contextual ALA-LC conformance | PARTIAL | Initial `ʻ`, medial `w` clusters, contextual `ວ`, unsupported vowels, loanword and word-boundary handling remain incomplete |
| Automatic profile detection | PARTIAL | Heuristic fixtures exist; broad real-world false-positive/negative corpus absent |
| RTGS-for-Lao | BLOCKED | No complete normative Lao-specific adaptation table and reviewed examples |
| Informal/French-style/karaoke mixed romanization | DEFERRED | Define scope and source-backed sample corpus first |
| Independent phonetic accuracy validation | BLOCKED | Rights-cleared, expert-adjudicated IPA gold corpus remains empty (0 examples) |
| Physical-device and assistive-technology QA | BLOCKED | Requires human review on actual devices and screen readers |
| PR #145 neural-first CLI default | BLOCKED | Explicit architecture decision required; stage-one API already exists on main |

## PR #182 implementation and evidence

The LOC ALA-LC 2012 table differs from BGN/CLDR in both initial and final positions. The browser adapter now uses profile-specific source crosswalks:
- initial `ຊ` → `s` and `ຍ` → `ny`;
- final values include `ດ` → `t`, `ບ` → `p`, `ຣ/ລ` → `n`, and final `ວ` → `o`;
- final `ຍ` is checked as the closing `i` of the `ai`/`āi` diphthong (Note 2), not as a consonant coda;
- BGN/CLDR crosswalk behavior remains unchanged.

Primary evidence: [Library of Congress, ALA-LC Lao Romanization Table (2012), pp. 1–3, Notes 1, 2 and 4](https://www.loc.gov/catdir/cpso/romanization/lao.pdf). The implementation does not claim full ALA-LC conformance or infer unsupported Ukrainian values.

## Verification

- Exact-head Verify #4128 / run 43722541781 passed: 350 Python, 188 Node/browser-engine and 28 Chromium tests; IPA-gold schema, repository data/evidence audit, external-G2P harness syntax/CLI, locked install, static build, generated-data reproducibility and built-page/asset checks passed.
- Post-merge Verify #4131 / run 43722677303 passed on current main: 350 Python, 188 Node/browser-engine and 28 Chromium tests; all validation, build, reproducibility and built-page checks passed.
- Pages deployment #98 / run 43722677302 passed: static artifact built, deployed, and live smoke-tested. The smoke test fetched both public pages and required JS/CSS/data assets from the deployed site and confirmed deterministic-only deployment.
- Initial Verify #4126 / run 43722473630 failed four new tests because the selected profile was not passed into segmentation-time source validation. The missing argument was corrected; exact-head Verify #4128 and post-merge Verify #4131 passed.
- Local tests were not run; no local result is claimed.
- Runtime and docs changes are merged; no release tag was published.

## Next safe work

Keep full contextual ALA-LC conformance PARTIAL until initial `ʻ`, medial `w` clusters, unsupported vowels, contextual `ວ`, loanword and word-boundary behavior receive source-backed parsing and reviewed target decisions. Keep RTGS and independent IPA gold blocked by missing normative/adjudicated evidence. Leave PR #145 untouched pending the explicit architecture decision. Repository readiness remains an engineering-verified partial research prototype, not a linguistically validated universal converter.

---

# Latest continuation checkpoint — 2026-11-15 (PR #179 merged)

**Starting `main`:** `034a2db1f912cd3bc0d552678871c73446977e9c`  
**PR #179 merge / current `main`:** `914575d57ee0ab9366b82704e80b5fd9aa605a64`  
**PR #179:** [docs: checkpoint PR 178 and reconcile neural PR 145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/179) — merged.  
**PR #179 exact-head Verify #4099:** [run 43719676086 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43719676086).  
**Post-merge main Verify #4100:** [run 43719754394 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43719754394).  
**Latest runtime Pages deployment:** #97 / [run 43709787334 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43709787334), runtime from PR #176. PRs #177–#179 are documentation-only; no new runtime deployment was required.

## Current repository and PR state

The default branch is `main`, confirmed at `914575d57ee0ab9366b82704e80b5fd9aa605a64`. The only open PR is [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145), “Make MekongPhon Neural the primary Lao-to-IPA stage”. A fresh compare against current main reports 24 commits ahead and **310 commits behind**, with 13 changed files. The typed stage-one IPA API already exists on main; the unresolved proposal is the neural-first CLI/Python default and target-adaptation opt-in. Maintainer comments defer this product-contract change pending an explicit architecture decision. **Disposition: BLOCKED; leave #145 open and untouched.** Do not merge or rebase its stale branch wholesale.

## Current task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| Direct BGN/PCGN-derived CLDR romanization input | DONE_VERIFIED | PR #172 merged; exact-head verification passed |
| Bounded ALA-LC 2012 subset | DONE_VERIFIED | PR #173 merged; LOC-derived supported forms and exact-main CI |
| Fail-closed guard for enumerated unsupported ALA-LC forms | DONE_VERIFIED | PR #176 merged; exact-head Verify #4092 and main Verify #4094 passed |
| Documentation synchronization and current-main reconciliation | DONE_VERIFIED | PRs #177–#179 merged; exact-head and post-merge Verify #4095–#4100 passed |
| Full contextual ALA-LC conformance | PARTIAL | Initial `ʻ`, medial `w` clusters, contextual `ວ`, loanword and word-boundary handling need source-grounded parsing and reviewed Ukrainian target decisions |
| Automatic profile detection | PARTIAL | Heuristic fixtures exist; broad real-world false-positive/negative corpus absent |
| RTGS-for-Lao | BLOCKED | No complete normative Lao-specific adaptation table and reviewed examples |
| Informal/French-style/karaoke mixed romanization | DEFERRED | Define scope and source-backed sample corpus first |
| Independent phonetic accuracy validation | BLOCKED | Rights-cleared, expert-adjudicated IPA gold corpus remains empty (0 examples) |
| Physical-device and assistive-technology QA | BLOCKED | Requires human review on actual devices and screen readers |
| PR #145 neural-first CLI default | BLOCKED | Explicit architecture decision required; stage-one API already exists on main |

## Verification and execution limits

- PR #179 exact-head Verify #4099 / run 43719676086 passed.
- Post-merge main Verify #4100 / run 43719754394 passed all workflow steps: IPA-gold schema validation, repository data/evidence audit, Python tests, optional external-G2P syntax/CLI harness, locked browser-test dependency install, Node/browser-engine tests, build and canonical browser-data generation, generated-data reproducibility, real Chromium UI tests, and built-page/relative-asset checks.
- Exact test counts were not extracted from these runs; do not infer them from older commits.
- Runtime deployment #97 / run 43709787334 remains the latest successful deployed runtime and passed its live smoke test. Documentation-only PRs #177–#179 did not require a deployment.
- Local clone/test execution remains unavailable in this environment because the earlier clone attempt could not resolve github.com. No local test result is claimed.
- Historical branches remain preserved; no branch deletion, force update, blind merge, or PR #145 mutation was performed.

## Next safe work

No further ALA-LC Ukrainian mappings can be promoted without reviewed target-language evidence. RTGS and independent IPA gold remain blocked by missing normative/adjudicated sources. Continue only with source-backed structural analysis or an explicit owner decision on the neural-first CLI contract; avoid another documentation-only cycle unless new evidence or implementation changes the ledger.

---

# Latest continuation checkpoint — 2026-11-15 (PR #178 merged)

**Starting `main`:** `de9c2516d973f2cd721667e5505e86693cff453d`  
**PR #178 merge / resulting `main`:** `034a2db1f912cd3bc0d552678871c73446977e9c`  
**PR #178:** [docs: reconcile current main and PR 177 verification](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/178) — merged.  
**PR #178 exact-head Verify #4097:** [run 43712551810 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43712551810).  
**Post-merge main Verify #4098:** [run 43719400156 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43719400156).  
**Latest runtime Pages deployment:** #97 / [run 43709787334 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43709787334), deployed runtime code from PR #176. PRs #177 and #178 are documentation-only; neither required a new runtime deployment.

## PR and branch reconciliation

Only PR #145 remains open. Its head is `a70769d7005e40e15b68a3df181cadbfa4cce51f`; current `main` is 309 commits ahead and the PR head is 24 commits ahead (GitHub compare `main...head`, divergent histories). The PR changes 13 files and proposes making neural inference the default CLI/Python route with target adaptation opt-in.

The typed stage-one IPA boundary (`MekongPhonEngine.transcribe_ipa()`, `MekongPhonIPAResult`, and the public API) is already present on current `main` through separately merged work. The material unresolved change in PR #145 is therefore the default-selection/product contract, not the existence of the stage-one API. Its exact-head Verify runs #2588/#2589 and neural benchmark #42465378241 passed on the historical branch head, but those results do not certify its 24-commit-ahead branch against today's `main`. The current system specification explicitly keeps `hybrid-deterministic` as the default and neural inference as an explicit alternative. PR #145 also records maintainer comments that it must remain separate until the production architecture decision is revisited.

**Disposition: BLOCKED / leave open and untouched.** Do not merge, rebase wholesale, close, or change the default without an explicit owner-level architecture decision. If that decision changes, port/reconcile only the relevant CLI/API/tests against current `main`, then update the system specification, README, web/runtime deployment contract and acceptance tests together. Do not imply the static Pages UI uses MekongPhon; it remains browser-native deterministic JavaScript.

## Current task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| Direct BGN/PCGN-derived CLDR romanization input | DONE_VERIFIED | PR #172 merged; exact-head verification passed |
| Bounded ALA-LC 2012 subset | DONE_VERIFIED | PR #173 merged; LOC-derived supported forms and exact-main CI |
| Fail-closed guard for enumerated unsupported ALA-LC forms | DONE_VERIFIED | PR #176 merged; exact-head Verify #4092 and main Verify #4094 passed |
| Documentation synchronization for PR #176 | DONE_VERIFIED | PR #177 merged; exact-head Verify #4095 and main Verify #4096 passed |
| Current-main / PR #177 evidence reconciliation | DONE_VERIFIED | PR #178 merged; Verify #4097 and post-merge Verify #4098 passed |
| Full contextual ALA-LC conformance | PARTIAL | Initial `ʻ`, medial `w` clusters, contextual `ວ`, loanword and word-boundary handling need source-grounded parsing and reviewed Ukrainian target decisions |
| Automatic profile detection | PARTIAL | Heuristic fixtures exist; broad real-world false-positive/negative corpus absent |
| RTGS-for-Lao | BLOCKED | No complete normative Lao-specific adaptation table and reviewed examples |
| Informal/French-style/karaoke mixed romanization | DEFERRED | Define scope and source-backed sample corpus first |
| Independent phonetic accuracy validation | BLOCKED | Rights-cleared, expert-adjudicated IPA gold corpus remains empty (0 examples) |
| Physical-device and assistive-technology QA | BLOCKED | Requires human review on actual devices and screen readers |
| PR #145 neural-first CLI default | BLOCKED | Explicit architecture decision required; stage-one API already exists on main |

## Verification and execution limits

- PR #178 exact-head Verify #4097 / run 43712551810 passed all workflow steps.
- Post-merge main Verify #4098 / run 43719400156 passed all workflow steps: IPA-gold schema, repository data/evidence audit, Python tests, optional external-G2P syntax/CLI, locked browser-test dependency install, Node/browser-engine tests, build and canonical browser-data generation, generated-data reproducibility, real Chromium UI tests, and built-page/relative-asset checks.
- Exact test counts were not extracted from the #4097/#4098 job logs; do not infer them from older commits.
- Runtime deployment #97 / run 43709787334 succeeded and included a live smoke test. No new deployment was needed for documentation-only PRs #177/#178.
- Local clone/test execution remains unavailable in this environment because the earlier clone attempt could not resolve `github.com`. No local test result is claimed.
- Historical branches remain preserved; no branch deletion, force update or blind merge was performed.

## Next safe work

No further ALA-LC Ukrainian mappings can be promoted without reviewed target-language evidence. RTGS and independent IPA gold remain blocked by missing normative/adjudicated sources. The next actionable decision is whether the owner intends to change the CLI/Python default from deterministic to neural; until then PR #145 remains open and the current contract is preserved.

---

# Historical checkpoint — 2026-11-15 (PR #177 merged)

**Current `main`:** `de9c2516d973f2cd721667e5505e86693cff453d`  
**Starting point for this continuation:** `de9c2516d973f2cd721667e5505e86693cff453d`  
**PR #177:** [docs: record ALA-LC guard merge and deployment verification](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/177) — merged as the current commit.  
**PR #177 exact-head Verify #4095:** [run 43709949777 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43709949777).  
**Post-merge main Verify #4096:** [run 43710037579 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43710037579).  
**Latest Pages deployment:** #97 / [run 43709787334 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43709787334), deployed code from PR #176; PR #177 and this continuation are documentation-only.

PR #177 reconciled README, this handoff and the direct-input audit with the merged ALA-LC fail-closed guard and its verification. Its merge commit is the latest main head. The code-level runtime remains the PR #176 merge `05f2eb231e1bdbda7e12362383122c8f4fb50c70`; do not describe the documentation commit as a new runtime deployment.

## Current task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| Direct BGN/PCGN-derived CLDR romanization input | DONE_VERIFIED | PR #172 merged; exact-head verification passed |
| Bounded ALA-LC 2012 subset | DONE_VERIFIED | PR #173 merged; LOC-derived supported forms and exact-main CI |
| Fail-closed guard for enumerated unsupported ALA-LC forms | DONE_VERIFIED | PR #176 merged; exact-head Verify #4092 and main Verify #4094 passed |
| Documentation synchronization for PR #176 | DONE_VERIFIED | PR #177 merged; exact-head Verify #4095 and main Verify #4096 passed |
| Full contextual ALA-LC conformance | PARTIAL | Initial `ʻ`, medial `w` clusters, contextual `ວ`, loanword and word-boundary handling require source-grounded parsing and reviewed Ukrainian target decisions |
| Automatic profile detection | PARTIAL | Heuristic fixtures exist; broad real-world false-positive/negative corpus absent |
| RTGS-for-Lao | BLOCKED | No complete normative Lao-specific adaptation table and reviewed examples |
| Informal/French-style/karaoke mixed romanization | DEFERRED | Define scope and source-backed sample corpus first |
| Independent phonetic accuracy validation | BLOCKED | Rights-cleared, expert-adjudicated IPA gold corpus remains empty (0 examples) |
| Physical-device and assistive-technology QA | BLOCKED | Requires human review on actual devices and screen readers |
| PR #145 neural-first CLI default | BLOCKED | Conflicts with deterministic-default contract; requires explicit architecture decision |

## Verification and execution limits

- Latest main Verify #4096 / run 43710037579 passed all listed workflow steps: IPA-gold schema, repository data/evidence audit, Python tests, optional external-G2P syntax/CLI, locked browser-test dependency install, Node/browser-engine tests, build and canonical browser-data generation, generated-data reproducibility, real Chromium UI tests, and built-page/relative-asset checks.
- Exact test counts were not extracted from the #4096 job log; do not reuse counts from older commits.
- PR #177 exact-head Verify #4095 / run 43709949777 also succeeded.
- Runtime deployment #97 / run 43709787334 succeeded and included a live smoke test. No new deployment was needed for documentation-only PR #177.
- The local environment's earlier inability to resolve `github.com` prevented a local clone/test run. No local test result is claimed.
- Only PR #145 remains open; it is intentionally untouched pending the architecture decision. Historical branches remain preserved and are not to be merged or deleted mechanically.

## Next safe work

Do not invent Ukrainian values for `ʻ`, medial `w`, or unsupported ALA-LC vowels. Continue only where the source specifies a recoverable romanization structure and the target mapping has reviewed evidence. RTGS and independent IPA gold remain blocked until their evidence prerequisites are met. A new linguistic feature is not justified merely to reduce PARTIAL statuses.

---


# Historical checkpoint — 2026-11-15 (post-PR #174)

**Canonical base at this checkpoint:** `main` at `ed3afe5e4f090637d0feaa49fbe2d655cea1fc9e`  
**Continuation branch:** `docs/refresh-romanization-handoff-20261115`  
**Previous work:** PR #171 (repository/documentation consolidation), #172 (direct romanization input), #173 (ALA-LC 2012 conformance correction), and #174 (handoff/deployment evidence) are all merged. PR #171 merged as `bd16bf6eef98ac364d4bde8226187ab2c71d7fb9`; #173 as `3f4e2df2193ffbfad10a68bbdde30dc4f9f8c8f2`; #174 as `ed3afe5e4f090637d0feaa49fbe2d655cea1fc9e`.
**Open implementation PR inventory at this checkpoint:** #145 proposed a neural-first CLI default and remained unmerged because it conflicts with the deterministic-default contract; it remains open pending an explicit architecture decision.

# Latest continuation checkpoint — 2026-11-15 (PR #176 merged)

**Current `main`:** `05f2eb231e1bdbda7e12362383122c8f4fb50c70`  
**PR #176:** [fix: withhold unsupported ALA-LC vowel sequences](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/176) — merged as `05f2eb231e1bdbda7e12362383122c8f4fb50c70`.  
**Exact-head Verify #4092:** [run 43709710488 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43709710488).  
**Post-merge main Verify #4094:** [run 43709787347 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43709787347).  
**Pages deployment #97:** [run 43709787334 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43709787334), including deployed-site smoke test.

The PR added an evidence-backed fail-closed guard for LOC ALA-LC 2012 forms outside the implemented subset. The unsupported forms remain PARTIAL; no new Ukrainian target values were inferred. Its regression suite and all existing exact-head and post-merge checks passed. The README now points to this current main commit and exact-main evidence.

## Follow-up: fail-closed guard for unimplemented LOC ALA-LC vowels — 2026-11-15

**Base main:** `6a95b72d3a136c05cb1bc451b82486cf8170782e` (PR #175 merged)  
**Working branch:** `fix/ala-lc-unsupported-vowel-guard-20261115`

A complete re-read of the primary LOC 2012 table found ALA-LC forms outside the existing bounded subset: `ư`, `ư̄`, `œ`, `œ̄`, `ǫ`, `ǭ`, `ưa`, `ư̄a`, `iu`, `īu`, `īeo`. Note 4 also describes medial-`ວ` spellings `w`, `ūa`, and the `iu`/`īu`/`īeo` forms. Some adjacent-vowel sequences can be mis-segmented by the generic parser as multiple supported nuclei. The implementation now detects the unimplemented LOC forms and returns visible PARTIAL output for the entire fragment instead of a false-positive parse. This is a fail-closed guard only; it does not invent Ukrainian target values or claim these forms are supported.

Regression tests cover the full list above and LOC examples `khwā`, `khwǣng`, `būak`. The romanization matrix and direct-input audit now enumerate the complete known boundary. Source: [LOC ALA-LC Lao Romanization Table (2012), pp. 1–3](https://www.loc.gov/catdir/cpso/romanization/lao.pdf).

**Task ledger update:** bounded ALA-LC support is DONE_VERIFIED only for its enumerated supported forms. Fail-closed handling of the identified unsupported forms is also DONE_VERIFIED: PR #176 merged and exact-head Verify #4092 plus post-merge Verify #4094 passed. Full contextual ALA-LC remains PARTIAL. No Ukrainian mapping has been added for the newly listed forms.

**Verification:** PR #176 exact-head Verify #4092 / run 43709710488 and post-merge main Verify #4094 / run 43709787347 succeeded; Pages deployment #97 / run 43709787334 and live smoke test succeeded. The evidence is specific to the merged commit `05f2eb231e1bdbda7e12362383122c8f4fb50c70`. Local clone/network limitations remain as recorded below.

## Verified current state

- PR #173's bounded ALA-LC normalizer corrections and PR #174's documentation/deployment reconciliation are present on `main`.
- Exact-main Verify #4084 / run [43698131800](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43698131800) succeeded on `ed3afe5e4f090637d0feaa49fbe2d655cea1fc9e`: 350 Python, 182 Node and 28 Chromium tests; repository/data/evidence audit, IPA-gold schema, external-G2P harness, locked install, build, generated-data reproducibility and built-page checks passed.
- GitHub Pages deployment #96 / run [43697882717](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43697882717) succeeded, including the live smoke test.
- The master handoff's older repository-consolidation entry below is a historical checkpoint. Its statement that PR #171 was open and awaiting CI was true at that snapshot but is superseded by the merge recorded above.
- The README's prior 2026-11-10 verification paragraph was stale; it is refreshed in the current continuation branch to point to the 15 November exact-main evidence.

## Current task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| Repository structure and branch metadata consolidation | DONE_VERIFIED | PR #171 merged; preserve historical refs and single `main` integration line |
| Direct BGN/PCGN-derived CLDR romanization input | DONE_VERIFIED | PR #172 merged; exact-head tests passed |
| Bounded ALA-LC 2012 vowel, onset/coda and positional subset | DONE_VERIFIED | PR #173 merged; LOC-derived fixtures and exact-main Verify passed |
| Full contextual ALA-LC conformance | PARTIAL | Initial `ʻ`, medial `w` clusters, contextual `ວ`, loanword and word-boundary behavior need source-grounded parsing and reviewed Ukrainian target decisions |
| Automatic romanization-profile detection | PARTIAL | Heuristic works on tested markers; broad real-world false-positive/negative corpus absent |
| Ambiguous/unsupported input preservation; no invented IPA from Latin-only input | DONE_VERIFIED | Explicit partial output; direct route remains separate from IPA-first pipeline |
| RTGS-for-Lao | BLOCKED | No complete normative Lao-specific adaptation table and reviewed Lao samples in the registered evidence |
| Informal/French-style/karaoke variants | DEFERRED | Define scope and a source-backed sample corpus before implementation |
| Independent phonetic accuracy validation | BLOCKED | Independent adjudicated IPA gold remains 0; requires rights-cleared source material and Lao-specialist annotation/adjudication |
| Physical-device and assistive-technology QA | BLOCKED | Requires human review on actual devices and screen readers |
| PR #145 neural-first CLI default | BLOCKED | Requires explicit architecture decision and coordinated spec/CLI/docs/test changes |

## Next technically safe work

Continue only with rules whose input romanization and output interpretation are unambiguous under the cited standard. Do not assign a Ukrainian value to initial `ʻ`, medial `w`, or contextual `ວ` by guesswork. Before expanding those rules, establish exact LOC note scope, determine whether the romanized string preserves enough positional information, and obtain reviewed target decisions. RTGS and independent IPA gold remain blocked for lack of normative/evaluated evidence. No code-level linguistic change is justified solely by a desire to reduce the PARTIAL count.

**Local execution limitation:** the previous local clone attempt could not resolve `github.com`; no local test result is claimed for this continuation. Use exact-head GitHub Actions as the required verification gate for this documentation-only update.


## Repository structure and branch consolidation — PARTIAL, 2026-11-15

**Working branch:** `chore/repository-structure-branch-consolidation-20261115`  
**Starting main:** `4197d4212a935ee59216b1a7f9bdd112dceabb6e`  
**Current audit:** [Repository structure and branch consolidation](audits/current/REPOSITORY-AND-BRANCH-CONSOLIDATION-2026-11-15.md)  
**Documentation PR:** [#171](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/171) — merged as `bd16bf6eef98ac364d4bde8226187ab2c71d7fb9`.

- Confirmed `main` is the default branch and compared it with the newest repository commit found; both resolve to `4197d4212a935ee59216b1a7f9bdd112dceabb6e`.
- Inventoried 37 branch refs (including `main`) and compared all 36 non-main refs with `main`. No non-main branch is an ahead-only fast-forward candidate; the refs are divergent or behind.
- Confirmed recent PRs #163, #164, #165, #167, #168, #169 and #170 merged. PR #166 is closed unmerged as a duplicate. PR #145 is the only open PR returned by the open-PR search and conflicts with the deterministic-default contract.
- Preserved the existing documentation architecture and added a dated consolidation audit. Refreshed README and documentation-index links.
- No historical branch was merged, deleted or force-updated. This avoids reintroducing stale snapshots and superseded experimental defaults. Historical refs remain intact.
- Full branch inventory and status ledger are in the current audit. File-level review of every old branch is not claimed complete; only demonstrably missing behavior should be ported after diff/test review.

**Task status:** documentation architecture and branch metadata inventory are `DONE_VERIFIED`; exhaustive file-level review of every historical branch is `PARTIAL`; PR #145 is `BLOCKED` pending an explicit architecture decision; independent IPA gold and manual device/accessibility QA remain blocked as previously documented.

**Verification:** GitHub metadata/search/compare operations and source-document reads completed. Local clone, Python/Node/Chromium tests, data audit, build, generated-data drift check, Pages deployment and manual QA were not run in this session. PR #171 subsequently merged as `bd16bf6eef98ac364d4bde8226187ab2c71d7fb9`; see the current continuation section at the top of this handoff. Do not reuse historical CI results as evidence for this branch.

## Ukrainian editorial and interface-quality pass — PARTIAL, 2026-11-10

**Branch:** `quality/ukrainian-editorial-audit-2026-11-10`  
**Base main:** `3dd77a4ea080ce700cb0a131114470ad43de0b94`  
**Scope:** apply selected guidance from Vercel Web Interface Guidelines, blader/humanizer, Anthropic frontend-design and obra/superpowers to the existing Woven Editorial site. No runtime dependency or copied skill tree is added.

### Changes made

- Added [the Ukrainian editorial standard](../UKRAINIAN-EDITORIAL-STYLE.md): Ukrainian-first interface language, when English identifiers remain, localized language tags, natural copy, contextual review of AI-writing patterns, evidence preservation and design restraint.
- Replaced the English-facing `Lao → Українська` brand wording with `Лаоська → Українська` on both public pages.
- Corrected the romanization output language from `lang="en"` to `lang="lo-Latn"`; kept IPA as `und-fonipa` and Lao input as `lo`.
- Replaced user-facing `IPA gold corpus`, `PROVISIONAL`, unexplained craft terms and English link labels with Ukrainian explanations while retaining exact model, standard, font and source identifiers.
- Re-read the complete public copy and rewrote staged contrasts, abstract closers, repeated explanations and marketing-like claims into direct Ukrainian. Preserved all figures, benchmark caveats, dialect scope, IPA uncertainty and source references.
- Changed all-caps UI and methodology labels to sentence case; removed forced uppercase from analysis captions.
- Added explicit `name` and `autocomplete="off"` to the local Lao text field, plus intentional tap feedback and `touch-action: manipulation`.
- Added static regression assertions for Ukrainian branding, language metadata, sentence-case labels, English leakage, technical-term explanations and touch behavior.
- Preserved all input/output element IDs, the 14 methodology anchors, all 3 tables, the Woven Editorial concept, the IPA-first product contract and the engine implementation.

### Methodology applied

- **Vercel Web Interface Guidelines:** checked semantics, labels, language metadata, focus, reduced motion, touch targets, typography, input behavior, responsive overflow and state feedback. Fixed the concrete language-tag, input-metadata, uppercase-label and touch-feedback issues identified in the current code.
- **Humanizer:** applied its structural review (staged contrasts, repeated closers, forced triads, inflated language, decorative formatting and chat residue) as editorial prompts, not as a mechanical denylist. Kept real technical distinctions and all evidence-bearing claims.
- **Anthropic frontend-design:** retained a subject-specific visual identity, one restrained woven motif, purposeful typography and motion, and rejected generic SaaS-card/gradient decoration.
- **Superpowers:** scoped changes to existing seams, added acceptance tests before implementation, and will use exact-head CI for full verification.

### Task ledger

| Item | Status | Acceptance evidence |
|---|---|---|
| Ukrainian editorial standard and source mapping | DONE_IMPLEMENTED | `docs/UKRAINIAN-EDITORIAL-STYLE.md`; docs index and AGENTS reference |
| Public language and terminology cleanup | DONE_IMPLEMENTED | `index.html`, `system.html`, `web/app.js` |
| UI language metadata and input semantics | DONE_IMPLEMENTED | `lang="lo-Latn"`, named textarea, autocomplete policy |
| Sentence-case and touch presentation | DONE_IMPLEMENTED | `web/styles.css`, static tests |
| Regression coverage | DONE_VERIFIED | Static/editorial and browser assertions pass on exact PR head; Verify run #42883137574 |
| Vercel guideline review | PARTIAL | Code-level findings fixed; 350 Python, 160 browser-engine and 22 Chromium tests pass. Physical-device and manual screenshot review remain pending |
| Manual screenshot, physical-device and dedicated assistive-technology review | BLOCKED | CI covers Chromium viewports, focus, roles, touch and reduced motion; no physical-device or independent screen-reader session available |
| Linguistic accuracy | UNCHANGED / EVIDENCE-LIMITED | No phonological code or corpus changed; independent adjudicated IPA gold remains 0 |

**Verification:** local shell access cannot resolve `github.com`, so cloning and local test execution were unavailable. Latest exact-head GitHub Actions Verify run [#42883622543](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42883622543) passed on commit `836878509bbe9b2a8806b112cfa2e0e5c51460cd`: 350 Python tests, 160 browser-engine tests and 22 Chromium UI tests; data/evidence audit, independent IPA gold schema validation, optional external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks also passed. Earlier failures were stale copy assertions; those expectations were corrected before the green run. No Pages deployment was triggered because the PR remains unmerged. The independent expert-adjudicated IPA gold set remains empty (0), so linguistic accuracy is still evidence-limited.

**CI evidence so far:** first PR Verify run [#42881436157](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42881436157) passed Python, engine and build steps but failed 4 of 22 Chromium assertions because browser tests still expected the previous all-caps statuses and the English `PROVISIONAL` token. Updated those assertions in `tests/browser/site.spec.js`. Run [#42882782069](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42882782069) then passed 159/160 browser-engine tests; the sole failure was another stale copy assertion for the previous romanization explanation. Updated that assertion to the new Ukrainian wording. Rerun [#42882961437](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42882961437) failed one remaining stale assertion for the explicit 10 November 2026 status date; restored the date in the simplified paragraph. A new exact-head run is required.

## Complete public website copy rewrite — 2026-11-10

**PR:** [#168 — merged](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/168)  
**Branch:** `docs/site-copy-rewrite-lao-editorial-20261110`  
**Base main:** `ee4dee5f6c6e8abfdb47069fca3894617648684d`  
**Implementation scope:** `index.html`, `system.html`, `web/app.js`, browser/static content tests, README and canonical handoff/audit.  
**Plan:** [2026-11-10 Lao site content rewrite](../superpowers/plans/2026-11-10-lao-site-content-rewrite.md) (relative link in audit is `../../superpowers/plans/2026-11-10-lao-site-content-rewrite.md`).

### What changed

- Rewrote the service page's Ukrainian copy, labels, action names, metadata, helper text, empty state, output descriptions and research-status explanation. Rewrote runtime-generated trace labels, copy feedback, error/empty states, romanization explanation and low-confidence notes in `web/app.js`. The primary heading and all JS-facing IDs remain stable; the service remains action-first.
- Rewrote all 13 existing methodology sections in plain, evidence-aware Ukrainian and added section 14, which explains why the visual identity is called **Woven Editorial**.
- The design explanation distinguishes the abstract rhythm/structure of weaving from any single Lao community or textile motif; explains paper/silk, Mekong green, indigo, lac-red, and the roles of Noto Sans Lao, Manrope and IBM Plex Mono; and links the design system and source research.
- Updated the visible research date to 10 November 2026 and clarified that schema-8 benchmark concordance is dictionary-seeded, not independent phonetic accuracy. The independent expert-adjudicated IPA gold corpus remains 0.
- Rephrased the fallback contract: known provisional fragments pass through the ordinary IPA → Ukrainian adapter, unresolved positions remain `?`, low confidence stays visible, and tone is not guessed.
- Updated accessible names in browser tests and static content checks for the new labels, date, section count and design rationale.
- Refreshed the service app script cache key. No engine code, linguistic rule, benchmark data, source registry, model, dependency or inference runtime changed.

### Skill and source review

Searched GitHub for suitable skill references and read the relevant guides from Anthropic frontend-design, UI UX Pro Max, Impeccable, Emil Kowalski design engineering and taste-skill. Applied subject-grounded copy, clear user vocabulary, accessibility-first controls, restrained motion and non-template visual voice. Process guidance reviewed: Superpowers brainstorming, writing-plans, TDD, executing-plans and verification-before-completion; Product Design get-context.

The page copy links to W3C Lao Script Resources, Ueda's Vientiane phonology study, Global InCH's account of Lao textile technique variation, CLDR/BGN-PCGN documentation and repository research. These sources support the descriptions; the design does not claim that all Lao textiles share one visual grammar.

### Verification ledger

| Item | Status | Evidence |
|---|---|---|
| Complete service-page copy rewrite | DONE_VERIFIED | `index.html`; all existing UI IDs retained |
| Complete methodology rewrite and concept section | DONE_VERIFIED | `system.html`; sections `s1`–`s14`; 3 tables retained |
| Browser accessibility labels | DONE_VERIFIED | `tests/browser/site.spec.js` |
| Static copy/design contract tests | DONE_VERIFIED | `tests/web-layout.test.mjs` |
| README and plan/handoff documentation | DONE_IMPLEMENTED | README and plan created; handoff/audit update in this branch |
| Linguistic accuracy | UNCHANGED / EVIDENCE_LIMITED | No new gold labels or accuracy claims; independent IPA gold remains 0 |
| Live visual/device review | PARTIAL | Automated browser tests cannot replace physical-device and screen-reader review |

**Merged main:** `a052b5b97fe2518497cddda8a45c76d80cb864a0`. **Exact-PR-head Verify:** [#42875206898 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42875206898). **Exact-main Verify:** [#42875399018 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42875399018), with 350 Python, 155 Node and 22 Chromium tests. **Pages deployment:** [#42875399023 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42875399023); build, 155 Node, 22 Chromium, deterministic-only artifact checks, deployment and live smoke test of both pages plus app/CSS succeeded. **Live:** https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/. Manual physical-device/screen-reader QA remains partial; independent IPA gold remains 0.

## Website visual redesign — DONE_VERIFIED, 2026-11-10

**PR:** [#163 — Lao woven editorial website redesign](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/163), squash-merged.  
**Starting main:** `2a7c8fe95394bfd587f2ff24086eac1a16ddd4eb`  
**Merge/final implementation SHA:** `9254bd4ecf014a6a5634ac05cebf0d227077977d`  
**Exact-main Verify:** [#42847422102 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42847422102)  
**Pages deployment:** [#42847422106 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42847422106)  
**Live service:** https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/

The service and methodology pages now share the Woven Editorial visual system. The home page is an operative language workbench with a compact editorial hero; the methodology is a 13-section reading experience with a responsive contents rail. The shared CSS introduces paper/silk, Mekong green, indigo and restrained lac red, with Manrope, Noto Sans Lao and IBM Plex Mono roles. The signature woven band abstracts repeated crossings and rhythm from textile construction; it does not reproduce the Naga as generic UI decoration.

The service page retains all JavaScript-facing IDs, the default deterministic IPA-first route, the separate syllabic romanization method, the Ukrainian-first result hierarchy, and collapsed syllable analysis. The methodology page retains all 13 sections and 3 tables. No engine, linguistic rule, source data, model, runtime dependency or generated browser data was changed.

**Verification evidence**
- Exact-main Verify #42847422102: **344 Python, 152 Node, 22 Chromium tests passed**; repository data/evidence audit, independent IPA-gold schema validation, optional external-G2P syntax/CLI checks, build, generated-data reproducibility, and built-page/relative-asset checks passed.
- Pages run #42847422106: build passed; **152 Node and 22 Chromium tests passed**; deterministic-only artifact checks, artifact upload, Pages deployment, and live same-origin smoke test of both HTML pages and browser assets passed.
- Responsive browser coverage: service widths 320/390/640/768/1024/1440px; methodology widths 320/390/768/1024/1440px; 200% text zoom, keyboard flow, touch controls, reduced motion, and 44px touch targets.

**Remaining limitation — PARTIAL manual visual QA:** no human visual review on physical devices or dedicated screen-reader hardware was performed. Automated browser checks prove the tested layout and interaction contracts, not subjective visual polish or assistive-technology compatibility.

**Superdesign note — BLOCKED:** the local `npx --yes @superdesign/cli@latest` preflight timed out because the shell could not resolve public npm/GitHub hosts. The user explicitly declined switching to Work mode, so no Work mode was used and no Superdesign canvas draft is claimed. The repository implementation proceeded with the supplied taste-skill, frontend-design, Impeccable, Emil Kowalski design-engineering guidance, and the applicable Superpowers/Product Design workflow guidance.

## Post-merge and Pages deployment closeout — 2026-11-10

**Implementation merge commit:** `68aa563ebc13da7e49da533e46301d43c13b5810` (PR #159 squash-merged). **Documentation checkpoint:** `ee6ced771fd5be553443741fb6007681bd4d2f31`; exact-head Verify [#42809109496 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42809109496).  
**Starting main:** `0a91bb62d48a6110d5129460fae4efee580863f2`.  
**Implementation commit:** `8c7fffe99746e21769ee40e92818f5e10fa5081c`.  
**Final PR branch head:** `24463a385a78a3182a23ef760fb9fe2c2e023450`.  
**Exact-head Verify:** [#42796863636 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42796863636).  
**Mainline build + Pages deployment:** [#42797184810 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42797184810).

### Verified behavior

The primary `hybrid-deterministic` route assembles browser output from transformed per-word syllables. When full parsing cannot establish a complete reading, registered grapheme-position hints are wrapped in a typed `PROVISIONAL` IPA result and passed through the ordinary IPA → Ukrainian adapter. Unresolved positions remain `?`; browser details and CLI disclose low confidence; tone is not inferred. Regression input `ກາລ` renders `кал?`. This is visible-output coverage, not accepted IPA coverage or phonetic accuracy. No direct Lao-grapheme → Ukrainian shortcut was introduced.

### Verification evidence

- Verify #42796863636: 337 Python tests, 155 Node tests and 19 Chromium UI tests passed; corpus structure, repository data/evidence audit, external-G2P syntax/CLI, locked browser dependencies, build, generated-data reproducibility and built-page/relative-asset checks passed.
- Pages workflow #42797184810: build job passed; 155 Node tests and 20 Chromium tests passed against the built site; artifact validation/upload passed.
- Deployment and live same-origin smoke-test passed. It fetched both HTML pages, app/data/CSS, Hybrid v2 bundle, WASM loader/binary, ONNX encoder/decoder, both tokenizer JSON files, model manifest, model LICENSE/NOTICE and third-party notices; pinned model identity/revision and Apache notices were checked.
- Live site: [GitHub Pages](https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/). The earlier `syncing_files` delay is historical, not the final outcome.

### Current task ledger

| Work item | Status | Evidence / acceptance |
|---|---|---|
| Typed provisional fallback through Ukrainian IPA adapter | DONE_VERIFIED | Python/browser implementation and regressions; `кал?` for `ກາລ`; Verify #42796863636 |
| Browser aggregate output uses transformed fallback | DONE_VERIFIED | Node and Chromium regressions; Pages build passed |
| Low-confidence disclosure in browser and CLI | DONE_VERIFIED | `?` explanation and explicit no-tone-inference note |
| GitHub Pages deployment | DONE_VERIFIED | #42797184810; live same-origin smoke-test passed |
| Independent adjudicated Lao IPA gold | BLOCKED / evidence-limited | Gold remains 0; qualified annotators, adjudication, fixed profile/convention, source locators and rights-cleared examples required |
| Manual accessibility/device QA | PARTIAL | CI does not establish screen-reader, keyboard-only, mobile-device or manual visual QA |
| Pali/Sanskrit and Khmu pronunciation outside modern-Lao core | DEFERRED | Keep unsupported units unknown; do not invent modern-Lao readings |
| PR #145 neural-first proposal | DEFERRED / owner decision | Open and untouched; conflicts with adopted hybrid-deterministic default |
| Branch protection / required checks | BLOCKED / owner decision | GitHub reports `main` unprotected; no settings changed |

### Repository-structure reference review

Inspected the visible root layouts and README navigation of [unlazy](https://github.com/Leonxlnx/unlazy), [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [superpowers](https://github.com/obra/superpowers), [mattpocock/skills](https://github.com/mattpocock/skills) and [ponytail](https://github.com/DietrichGebert/ponytail). Transferable patterns: concise task-oriented README; one agent-instruction entry; explicit glossary/scope; separation of docs, research, references, scripts, tests and templates; reproducible gates; and host-specific adapters only when a product is actually distributed across agent hosts. This repository is a language engine, not a generic agent-skill plugin, so plugin manifests and multi-host adapter trees were not copied. See [repository structure and documentation contract](REPOSITORY-STRUCTURE.md).

### PR and governance reconciliation

PR #159 merged as the current main commit. PR #145 remains open and untouched; no neural-first architecture switch was made. No user branch was force-pushed or deleted. GitHub reports `main` unprotected; configuring rulesets/required checks remains an owner-level decision.

**Readiness:** deployed, engineering-verified research prototype; not linguistically release-ready. Independent adjudicated IPA gold remains 0 and manual accessibility QA remains partial.

---

## Grapheme fallback output and documentation reconciliation — 2026-11-10

**Starting main:** `0a91bb62d48a6110d5129460fae4efee580863f2`.  
**Implementation commit verified:** `8c7fffe99746e21769ee40e92818f5e10fa5081c`.  
**Exact-main Verify:** [#42776630426 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42776630426), on the starting SHA above. The workflow completed IPA-gold structure validation, repository data/evidence audit, Python tests, external-G2P harness syntax/CLI validation, locked browser dependency install, browser-engine tests, browser-local inference runtime installation, build, generated-data reproducibility, Chromium UI tests and built-page/relative-asset checks.

### Owner requirement and actual implementation

The requested behavior is a rendering guarantee with honest confidence, not a claim that every Lao character has an independently established pronunciation:

- The normal pipeline remains Lao orthography → structural/phonological analysis → typed IPA → Ukrainian adapter → practical Ukrainian orthography.
- If the full parse cannot produce a complete reading, the primary `hybrid-deterministic` route constructs a typed `PROVISIONAL` sequence from registered grapheme-position hints and explicit unknown units.
- The same IPA → Ukrainian adapter maps known provisional IPA runs; unknown units become `?`. It does not transliterate Lao graphemes directly.
- The result remains `PROVISIONAL` / `EVIDENCE LIMITED`; no status is upgraded and no tone is inferred.
- The frozen compatibility profiles retain their prior withholding behavior. Romanization remains separate and is not a pronunciation fallback.
- The typed provisional fallback already existed, but the browser aggregate-output builder assembled the final string from pre-fallback syllable objects. As a result, the details contained `кал?` while the main output still showed `⟦ກາລ⟧`. The builder now aggregates the transformed word groups, preserving spaces and word boundaries.

### Changes in this continuation branch

- Browser detail rows explicitly say **Низька впевненість**, explain that `?` marks unresolved positions and state that tone was not inferred.
- Fixed the browser output-assembly defect; both the browser engine and real Chromium UI now assert the final Ukrainian string `кал?` for `ກາລ`.
- Text CLI reports the same low-confidence contract alongside Ukrainian output, provisional IPA and unresolved graphemes.
- The grapheme fallback guide is rewritten to describe the actual typed adapter behavior, confidence levels, output contract, scope limits and acceptance metrics.
- Documentation navigation and the master/audit handoff are reconciled; the previous statement that preview IPA is never sent to the adapter is explicitly superseded.
- No canonical phonological registry, pronunciation label, corpus record, licence, benchmark score or accuracy claim is added.

### Task ledger

| Work item | Status | Evidence / acceptance |
|---|---|---|
| Existing Python typed provisional fallback | DONE_VERIFIED (starting-main engineering state) | `src/lao_ukrainian/grapheme_preview.py`, `phonetic_result.py`, `target.py`; regression `tests/test_grapheme_preview.py`; exact-main Verify #42776630426 |
| Existing browser typed provisional fallback | DONE_VERIFIED (starting-main engineering state) | `web/engine.js` provisional adapter path; `web/engine.test.js`; exact-main Verify #42776630426 |
| Explicit low-confidence wording in browser details and aggregate output | DONE_VERIFIED | `web/app.js` plus updated real-Chromium assertion in `tests/browser/site.spec.js` |
| Explicit low-confidence wording in text CLI | DONE_VERIFIED | `src/lao_ukrainian/cli.py` plus updated `tests/test_grapheme_preview.py` |
| Correct canonical fallback documentation and navigation | DONE_VERIFIED | `docs/lao-grapheme-ipa-preview.md`, `docs/README.md`, this handoff and audit register |
| Linguistic accuracy of provisional hints | BLOCKED / evidence-limited | Independent expert-adjudicated IPA gold remains 0; requires qualified Lao phonetic annotation and adjudication |
| Unsupported Pali/Sanskrit/Khmu pronunciation | DEFERRED / out of modern-Lao core scope | Recognize and preserve; do not invent modern-Lao phonemes |

### Branch and PR handling

- Working branch: `fix/provisional-grapheme-output-docs-20261110`, created from the exact starting `main` SHA.
- No existing user branch was rewritten or deleted.
- PR #145 remains open and untouched: it proposes a different neural-first production-default architecture and is outside this fallback/documentation correction.
- Exact branch-head verification and PR review must be recorded after the branch CI completes; starting-main CI is not evidence that these new edits passed.

### Acceptance boundary

The target is 100% visible handling of valid input units, with a typed Ukrainian-side result and explicit uncertainty where the evidence is insufficient. This is not 100% confirmed phonetic coverage. The next genuine linguistic blocker remains independently adjudicated IPA evidence; automated tests cannot resolve it.

---

## Unified Lao → IPA hybrid arbitration contract — 2026-11-08

The current `main` branch already has `hybrid-deterministic` as the default engine. This entry reconciles what “combine all engines” can mean without conflating IPA transcription, orthographic romanization, and model diagnostics.

### Existing implementation and verified coverage

- The production path is one deterministic engine: Lao Unicode → structural syllable parsing → Vientiane phonological baseline → evidence-gated MekongPhon-derived hybrid rules → typed IPA → Ukrainian adapter.
- The current hybrid rule registry contains nine aggregate vowel correspondences and two onset correspondences from the pinned MekongPhon training-split diagnostics. Selection is deterministic by priority/specificity; declaration order is irrelevant and equal-rank conflicting outputs raise a conflict.
- Hybrid rendering coverage is already `DONE_VERIFIED`: 1,000/1,000 HVULao inputs and 21,680/21,680 units; 100/100 held-out MekongPhon inputs and 169/169 units. The distribution includes SUPPORTED, UNCERTAIN, PROVISIONAL and passthrough units. This is not 100% supported IPA and not 100% phonetic accuracy.
- The merged hybrid default and the latest mixed-script / Lao-numeral rendering fixes remain in main. Frozen Vientiane and MekongPhon-reference profiles are compatibility profiles, not additional runtime voters.

### Engine integration matrix

| Engine / route | Role in the unified system | Why it is / is not a live IPA voter |
|---|---|---|
| Vientiane deterministic rules | Phonological baseline: syllable structure, segmental IPA and tone | Primary deterministic source; retained |
| MekongPhon-reference deterministic profile | Aggregate, train-split-derived IPA convention overrides | Already integrated into hybrid through 11 explicit rules; no model inference |
| MekongPhon tonal neural model | Optional external tonal IPA comparator | Not blindly merged: its flat output lacks trusted per-syllable alignment in the adapter; model disagreement is not proof of correctness |
| MekongPhon non-tonal neural model | Optional segmental IPA comparator | Cannot supply lexical tone; its non-tonal outputs must never overwrite or infer tone |
| Lao2IPA | External G2P comparator | Useful for differential diagnostics; not independent gold and not a source of automatic production exceptions |
| CLDR Lao-Latin / BGN-PCGN-aligned route | Separate orthographic romanization route | Not IPA; it omits phonological/tone information and must not vote on IPA or act as a fallback for phonetic uncertainty |
| Grapheme-position preview | Last-resort typed provisional hint source | Already used only through PROVISIONAL IPA-typed segments and UNKNOWN markers; never promoted to supported IPA |

### Deterministic arbitration policy

1. Parse the Lao source once and preserve source syllable boundaries, grapheme provenance and passthrough units.
2. Generate the default IPA from the Vientiane phonological baseline.
3. Apply only the 11 existing hybrid overrides whose provenance is recorded. A future override needs context-level evidence, a pinned source, a held-out comparison and a regression fixture; a frequency count alone is insufficient.
4. Treat neural and external G2P outputs as diagnostics unless a future adapter can prove source alignment, tone scope, model revision, and independent evaluation. Non-tonal engines may corroborate segmental phones only; they cannot decide tone.
5. Route only typed IPA / typed provisional segments through the Ukrainian adapter. Keep romanization outside this path.
6. If evidence conflicts or a structural parse is unsupported, preserve a deterministic visible result with UNCERTAIN / PROVISIONAL / UNKNOWN status. Do not hide the unit, guess a tone, or present an unresolved choice as certain.

This removes *algorithmic* ambiguity (same normalized input and same engine/data revision yield the same selected output). It cannot honestly remove *linguistic* ambiguity where sources disagree or evidence is absent. No majority vote can establish truth without an adjudicated reference.

### Task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| One default deterministic hybrid path | DONE_VERIFIED | Default API / CLI / browser use `hybrid-deterministic`; typed IPA-first adapter boundary |
| 100% valid-input rendering | DONE_VERIFIED | HVULao 1,000/1,000 and 21,680/21,680 units; MekongPhon holdout 100/100 and 169/169 |
| Vientiane + MekongPhon aggregate hybridization | DONE_VERIFIED | 11 evidence-traced overrides; deterministic conflict rejection |
| Neural / Lao2IPA diagnostic comparison | PARTIAL | Existing optional adapters and benchmark evidence; no independent adjudicated IPA gold |
| Automatic multi-model voting into production IPA | DEFERRED | Unsafe without aligned per-syllable candidates, tone scope and independent adjudication |
| Zero linguistic ambiguity / guaranteed correct IPA | BLOCKED | Independent expert-adjudicated IPA gold remains 0; requires qualified Lao phonetics review |
| User-supplied long-text regression | BLOCKED | The supplied material contains generated outputs, not the original Lao source string; exact end-to-end reproduction is not possible from output text alone |

**Readiness:** engineering-verified research prototype. Rendering coverage is complete for the tested valid-input domain; phonetic accuracy and full-language structural coverage remain unverified.

---

## Lao numeral crosswalk and IPA display correction — 2026-11-08

- Owner-provided long-form mixed-content input exposed a source-alignment defect in the separate CLDR romanization adapter: Lao numeral-only tokens (໐–໙) were not excluded from the source syllable group sequence, shifting all following Lao syllable crosswalk indices. The romanization syllable parser also treated Lao numeral tokens as unresolved rather than numeric passthrough.
- PR [#152](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/152) merged into `main` as `b1e014265c22d9a369ab9fe2cc3da6c2d57dca38`.
- Fix: Lao digits are numeric passthrough in the romanization adapter and are skipped when constructing the source syllable crosswalk, preserving alignment across dates and quantities.
- IPA display now omits passthrough units (digits, punctuation, foreign-script text) and uses `?` for unresolved Lao units rather than a misleading run of em dashes. This is a display policy only; it does not invent IPA or change phonetic rules.
- Exact-head Verify [42522532528](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42522532528) passed: 289 Python tests, 143 Node tests, 19 Chromium tests, corpus validation, repository audit, external-G2P syntax/CLI, locked install, build, generated-data reproducibility and built-site checks.
- GitHub Pages deployment is expected from the main-branch web asset change. Live deployment confirmation for this commit was not available during this run; do not infer publication from merge or CI alone.
- Linguistic scope unchanged: CLDR romanization remains provisional, and unsupported Lao phonology remains evidence-limited.

---

## Hybrid mixed-script partial rendering — 2026-11-08

- Owner correction: the default browser hybrid must not reject an entire message because visible non-Lao text, punctuation, symbols, emoji, or timestamps appear beside Lao. It renders supported Lao spans, preserves visible non-Lao units verbatim, retains an unsupported-character warning, and reports `PARTIAL`; it does not claim foreign text was phonetically transcribed.
- The change is hybrid-only. Frozen Vientiane and MekongPhon-reference compatibility profiles still reject mixed-script input. Unsafe C0/C1 controls and embedded BOM remain rejected; a leading text-stream BOM is stripped as before.
- Existing typed PROVISIONAL/unknown fallback for unsupported Lao structures is unchanged. Visible passthrough is not IPA, not a pronunciation claim, and not counted as IPA coverage.
- PR [#150](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/150) merged into main at `d0688d325c7450515ef42345ff1f7dec8d14f718`.
- Exact-head PR verification [42521697622](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42521697622) passed: 289 Python, 143 Node and 17 Chromium tests; repository audit, corpus gate, external-G2P harness syntax/CLI, build, generated-data reproducibility and built-site checks also passed.
- Post-merge main verification [42521799243](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42521799243) passed. GitHub Pages deployment [run 42521799240](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42521799240) completed successfully; deployment record [7641593395](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/deployments/7641593395) reports success. The live `web/engine.js` was fetched with HTTP 200 and contains the hybrid passthrough and PARTIAL branches.
- This verifies rendering behavior, not phonetic accuracy. The independently adjudicated IPA gold corpus remains empty; the fallback is not a substitute for linguistic adjudication.

---

## Hybrid 100% input-coverage implementation — 2026-11-08

- Owner requirement: the primary hybrid engine must render 100% of valid Lao input units. Low confidence is acceptable; silent omission is not. Rendering coverage is separate from evidence-backed IPA coverage and phonetic accuracy.
- Implementation: from_provisional_preview() in phonetic_result.py wraps registered grapheme-position IPA hints as PROVISIONAL segments and appends typed unknown markers for unresolved graphemes. target.py maps known provisional IPA runs through the normal correspondence adapter and renders ? for unknown segments; it does not read Lao graphemes or bypass the typed boundary. Hybrid may adapt structurally complete UNCERTAIN IPA while retaining UNCERTAIN status. Candidate ranking remains supported-IPA-only.
- Compatibility: Vientiane and MekongPhon-reference remain frozen; provisional coverage fallback and uncertain-result rendering are hybrid-only. Unsafe control characters remain rejected; the browser's primary hybrid preserves visible foreign-script characters and punctuation verbatim as passthrough units while continuing to analyse Lao spans. Frozen Vientiane and MekongPhon-reference profiles retain strict mixed-script validation. The fallback is not IPA and is excluded from IPA coverage/accuracy.
- Parity: browser engine mirrors the typed provisional sequence and target adaptation. The diagnostic preview remains a separate object; its hints are copied only into an explicitly PROVISIONAL PhoneticResult and are never promoted to SUPPORTED IPA.
- Verification status: exact-head Verify #42518974175 on code checkpoint c3aa7ea582fc88cda955cc635bb38b75b37590e8 passed: 289 Python, 140 Node and 17 Chromium tests, plus corpus/evidence, clean install, build, generated-data and built-site gates. This includes leading/embedded BOM normalization tests. Final BOM-normalized HVULao run #42518802702 passed 1,000/1,000 inputs and 21,680/21,680 units; zero invalid rows, zero unrendered inputs and zero runtime errors. Unit distribution: 16,452 SUPPORTED IPA, 19 UNCERTAIN IPA, 1,025 PROVISIONAL and 4,184 passthrough units. IPA coverage remains 97.8509% of phonetic syllables and 67.6% complete sentences; the latter is not rendering coverage.
- Held-out MekongPhon 100-entry benchmark #42518802728 passed the new hybrid gate on head dd61eb8e25b0ffd1832341b230644c4a526290b9: 100/100 inputs and 169/169 units rendered; 159 SUPPORTED, 1 UNCERTAIN and 9 PROVISIONAL units; zero runtime errors. IPA completeness remains 97/100, with 90 exact matches and 6.6445% CER against the pinned non-tonal dictionary reference (not independent gold). Vientiane and MekongPhon-reference rendering coverage were 95/100 and 90/100 respectively.
- Task ledger: HYBRID-RENDER-COVERAGE-001 — DONE_VERIFIED. Acceptance met: 1,000/1,000 valid HVULao rows and 21,680/21,680 units rendered, 100/100 held-out MekongPhon rows and 169/169 units rendered, explicit SUPPORTED/UNCERTAIN/PROVISIONAL distributions, invalid/empty input diagnostics, and unchanged independent-gold status (0).
- Accuracy boundary: no fallback IPA values, tone contours, lengths or phonological facts are invented. A ? is a visible unknown placeholder, not a successful pronunciation prediction.

---

## Primary engine decision — hybrid deterministic (2026-11-08)

- Owner decision: `hybrid-deterministic` is now the primary ClippyFirst engine for Lao → Ukrainian transcription.
- Python `analyze()` and `phonologize()`, the rules CLI and the browser engine default to the hybrid profile. The Vientiane phonological system remains its baseline; the deterministic selector applies only the existing evidence-gated MekongPhon aggregate correspondences.
- Explicit `vientiane` and `mekongphon-reference` profiles remain frozen for compatibility only; future engine implementation and optimization work targets hybrid only. Neural inference is not part of the default transcription path.
- PR #149 remains a draft stacked on PR #147 (which depends on PR #146). Therefore the new defaults are active on this continuation branch but are not yet on `main` or the deployed Pages site; the mainline switch takes effect after the dependency stack is reviewed and merged.
- This default change does not upgrade benchmark evidence: the 100-entry benchmark remains dictionary-reference-relative; HVULao remains a text coverage/runtime stress test; independent adjudicated IPA gold remains 0. Unsupported cases continue to fail closed.
- Task ledger: `HYBRID-DEFAULT-001 — DONE_VERIFIED` on the continuation branch (Python API, CLI, browser UI and tests); `MAINLINE-ROLLOUT-001 — PARTIAL` because PR #149 is still stacked on open PRs #147/#146 and has not reached `main`.
- Final code-and-documentation head `3458a98dced27f56fae93dac6814d842ead4fed6` passed exact-head Verify [run 42512614846 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42512614846): 283 Python tests, 136 Node tests and 17 Chromium tests passed; corpus validation, evidence audit, external-G2P CLI checks, clean locked browser install, build, generated-data reproducibility and built-site checks all passed. The public Python `analyze()` and `phonologize()` APIs, CLI and browser defaults select hybrid. Legacy baseline fixtures explicitly select `vientiane`; dedicated tests assert hybrid defaults.

---

## Engineering gate and corpus-coverage corrections — 2026-11-04

- The shared IPA corpus CLI previously emitted `release_ready: true` after checking only machine-verifiable corpus engineering conditions (adjudicated rows, frozen split minimums, one target-profile signature, one IPA kind and recorded redistributable source rights). It did not evaluate expert approval of the IPA convention, annotator/adjudicator qualifications, blind intake or expert-approved phonological contrast coverage.
- The success payload now reports `engineering_gate_passed: true` and `linguistic_release_readiness: "NOT_ASSESSED_BY_THIS_COMMAND"`. It lists six external acceptance gates not evaluated by this command: versioned expert-approved IPA convention; qualified independent annotators and separate adjudicator; controlled blind annotation/adjudication; expert-approved contrast coverage; independent corpus curator; and independent source-rights/license verification. It no longer emits `release_ready`.
- The engineering gate now separately requires at least **30 distinct adjudicated lexeme groups** by default, in addition to train/dev/test record minima. It reports both the number of distinct adjudicated groups and the configured minimum; repeated records within a single group cannot inflate the group-coverage count. Tests may lower the minimum explicitly for small synthetic fixtures.
- The tag/manual workflow is now named `IPA gold engineering-data gate`, and its minimum-count step explicitly says it is not linguistic release approval.
- Test-first evidence: regression-only commits produced expected Python-test failures on the old implementation (RED runs 41885511739, 41886222931, 41887097911). The final implementation on code-bearing commit `0110a74cd0b752638292f2d37767ccfbe4956b82` has exact-head hosted evidence: 41887413370; additional push workflow: 41887404350. Exact-head verify passed: Python tests, repository data/evidence audit, browser engine tests, generated-data reproducibility, Chromium UI tests, and built-page asset checks.
- Updated `tests/test_ipa_gold_corpus.py` to assert the exact status, six unevaluated gates, absence of the old `release_ready` key, distinct lexeme-group minimums, and positive group minimum validation. No IPA labels, phonological rules, corpus rows, source permissions or generated pronunciation data changed.
- No local checkout or local test execution was available in this connector session; all verification evidence listed here is from hosted GitHub Actions.

## Post-merge handoff audit — 2026-11-04

- The base `main` SHA for this implementation branch was `9162cedbec8868a511c8c0cd522f0f4332770f64`. This is an immutable branch-base fact, not a claim that it remains the live `main` head after this implementation PR is merged.
- Previous documentation checkpoint PR #133 had exact head `ca38541b51abd05fa3a6d9d069282a7a95c2397b`. Its diff was manually inspected; no CI status/workflow evidence surfaced for that PR head, so its CI remains **NOT VERIFIED**.
- The duplicate follow-up PR #134 was closed unmerged. The replacement implementation PR is #135; it includes the validator, regression tests, workflow-label correction, agent guidance and this handoff update. The branch's code-bearing implementation commit is `e45fea62bebc687f17513089971cbe33b2035f02`; GitHub PR metadata is the source of the eventual merge SHA.
- The exact-head workflow evidence and any still-running steps are recorded in the engineering-gate section above. This document intentionally records immutable branch-base history rather than a self-referential live-main SHA.
- Independent expert-adjudicated IPA gold remains 0; `data/benchmark/gold.tsv` remains header-only; empirical accuracy remains null. The profile confirmation does not substitute for expert convention approval, independent annotators/adjudicator, curator, blind intake, contrast coverage or independently verified source rights.

---


## Exact mainline checkpoint after methodology-gate adoption — 2026-11-04

- Verified `main` head: `7e6937dbe5c1e0a8e8f838a026cf62420bb48aba`. The two methodology/completion-gate PRs for this repository are merged; there are no open PRs at this checkpoint. No implementation, linguistic registry, source record, benchmark label, or generated artifact was changed by those PRs.
- Exact-head CI status at checkpoint: Lao verify run 41877175058 is QUEUED. These runs have not completed; do not record them as successful. Earlier green PR runs are not substitutes for this exact mainline head.
- GitHub branch metadata reports `main` as unprotected (no required status checks). This is a repository governance risk, not changed here; configuring branch protection or rulesets requires an owner decision and is outside this checkpoint.
- Independent expert-adjudicated IPA gold remains 0; `data/benchmark/gold.tsv` remains header-only; empirical accuracy remains null. LAO-GOLD-001 remains BLOCKED (independent adjudicated gold=0; gold.tsv header-only; target profile is already confirmed as contemporary central Vientiane Lao, careful citation-form speech (`lao-vientiane-careful-citation-v1`); the versioned IPA convention sheet, two independent annotators, third adjudicator, curator, private blind intake and rights-cleared 30 lexeme groups remain required). LAO-PHON-001 and LAO-ROM-001 remain PARTIAL; LAO-UI-001 remains TODO. Existing evidence and fail-closed behavior are preserved.
- Methodology upstream refresh: Unlazy remains at `16671491f6679ad9378f52604d3bc2415b4120c7`; Matt Pocock skills at `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`; Ponytail at `96608e078b2d5ea607c5c3b8b5a54d1c1fba6846`. Superpowers main has advanced to `22f0b463e7a5e579904dd6211a520321035526f7` (v7.0.2), one commit beyond the project's pinned v7.0.1 snapshot. Its delta is primarily harness/platform integration and skill-helper changes; no runtime dependency or unreviewed copy was imported. Keep the existing pinned reference reproducible unless a project-specific adoption is justified.
- Environment boundary: this checkpoint used GitHub's hosted repository/Actions APIs; no local checkout or local test execution was available. Do not claim local pytest/npm/Playwright results.
- Next actionable work: Continue with the controlled human IPA pilot and qualified review of the independent G2P disagreements; do not promote Goruut, MekongPhon, or Common Voice transcripts to gold.

---

# Master execution plan and chat handoff

## Verified mainline checkpoint — Lao Common Voice source (2026-11-04)

- Current main before this documentation checkpoint: `90ddc42537dad2292fc0a4b5614fc58f6a1ebba5` (PR #124). No open PRs; open research issues #99 (human IPA pilot) and #9 (independent G2P baseline review) remain.
- PR #124 registers `SRC-CV-LAO-27` and updates the triage, completion register and handoff. PR-head verify [41800307823](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41800307823) and post-merge main verify [41800496434](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41800496434) SUCCESS.
- Provider record: CC0-1.0, 223 clips / 0.40h, 193 validated / 0.35h, 16 speakers; accent data absent/blank for the small disclosed subset. The provider forbids speaker identification and re-hosting/re-sharing. It does not establish Vientiane speech.
- Independent gold remains 0; accuracy remains null. Human acceptance for issue #99 remains convention sheet, two independent annotators, third adjudicator, curator, blind intake, 30 source-located lexeme groups and item-level rights/profile review. Issue #9 still requires qualified review of 31 tone, 2 offglide and 4 segmental/vowel-sequence disagreements; 37 fixtures are not gold.


## Lao Common Voice audio rights checkpoint — 2026-11-04

- Added `SRC-CV-LAO-27` to the evidence source registry for Mozilla Common Voice 27.0 Lao: https://mozilladatacollective.com/datasets/cmu5odnv300xnmh070xkxthxo.
- The provider declares CC0-1.0, but its dataset-specific terms prohibit speaker identification and re-hosting/re-sharing. Release metrics: 223 clips / 0.40h total, 193 validated / 0.35h, 16 speakers, 11,071 text sentences. Accent is unreported/blank for the small disclosed subset; no specific Vientiane profile is established.
- **LAO-CV27-AUDIO-001 — PARTIAL.** Candidate provider-hosted audio for specialist screening only. Do not mirror the files. Acceptance: approve target profile, select exact clip/time spans, preserve transcript provenance, and complete blind double IPA annotation plus adjudication. The source does not change independent gold=0 or accuracy=null.

 — Lao → Ukrainian

## External reference evidence review — MekongPhon (2026-11-04)

- Reviewed the LREC 2026 paper, PDF methodology sections, public MekongPhon repository README/data/pipeline code, and the current repository snapshot.
- The seed lexicon is derived from historical dictionary IPA (Kerr 1972 for Lao; Headley 1977 for Khmer). The paper reports a two-author qualitative review of 500 seed entries: 97.2% Lao and 99.2% Khmer; the authors disclose that both reviewers are proficient second-language speakers, not native speakers.
- The sentence-level corpus is expanded by longest-match-first lexicon lookup over OPUS text, so it is not an independently transcribed sentence-level gold set. Its held-out evaluation is dictionary-seeded and must not be conflated with our blind adjudicated gold.
- The GitHub repository snapshot f80f6c1840c4818b51e05f2e00cded4701a5b662 declares no repository license and contains no root LICENSE. The paper's SEALang “Creative Commons open license” wording does not specify a license version. Rights remain UNKNOWN for redistribution/derivative use pending item-level verification.
- Disposition: retain as a candidate secondary lexical reference and optional external diagnostic; do not import into data/benchmark/records.jsonl or gold.tsv as independent gold. The existing human annotation/adjudication gate remains open.
- Primary evidence: https://aclanthology.org/2026.lrec-1.129.pdf; https://github.com/byu-matrix-lab/MekongPhon/tree/f80f6c1840c4818b51e05f2e00cded4701a5b662.


## Continuation update — strict JSON constants (2026-11-03)

- **JSON-INPUT-003 — DONE_VERIFIED:** JSONL corpus records and the license registry now reject JavaScript-only constants `NaN`, `Infinity`, and `-Infinity` through the JSON decoder's `parse_constant` hook. Diagnostics retain file and line context.
- **Regression coverage:** invalid constants in a corpus JSONL row and in `licenses.json`.
- **Test-first RED:** [41692621208](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41692621208) — exactly the two new regression tests failed before the parser change.
- **Implementation-head CI:** [41694083975](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41694083975) SUCCESS — 166 Python tests; 4 built-site browser tests.
- **Scope boundary:** this enforces RFC-compliant JSON syntax only; no corpus labels, license permissions, or gold records were changed.

## Continuation update — duplicate JSON keys in license registry (2026-11-03)

- **JSONL-INPUT-002 — DONE_VERIFIED:** the standalone `data/benchmark/licenses.json` registry is now parsed with the same duplicate-key rejection as JSONL corpus files. Duplicate top-level `licenses` and nested `redistributable` keys fail with path-qualified diagnostics; this prevents last-key-wins ambiguity in redistribution decisions.
- **Regression coverage:** duplicate top-level and nested license-registry JSON keys. Test-first RED: [41690095702](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41690095702); exact implementation-head CI: [41690255691](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41690255691) SUCCESS — 164 Python tests; 4 built-site browser tests.
- **Scope boundary:** no license grant is inferred or changed, and no source records or IPA labels are added. Existing rights evidence requirements remain in force.

## Continuation update — duplicate JSON object-key rejection (2026-11-03)

- **JSONL-INPUT-001 — DONE_VERIFIED:** `scripts/ipa_gold_corpus.py` now rejects duplicate JSON object member names at every nesting level. The parser reports the source path and line number instead of allowing Python's default decoder to silently retain only the last value.
- **Regression coverage:** duplicate top-level `record_id` and nested `orthography.text` keys, using otherwise valid corpus records.
- **Test-first RED:** 41687363405.
- **Exact implementation-head verification:** 41687689017 SUCCESS — 162 Python tests; 4 built-site browser tests.
- **Scope boundary:** this protects annotation/provenance/profile/split input integrity; no linguistic labels, source data, schemas, or gold rows were added or changed. Independent adjudicated gold remains 0; empirical accuracy remains null.

## Continuation update — strict benchmark TSV validation (2026-11-03)

- **Implementation commit:** `832ca08431ddca0f081234fcd02fbc5e0b92053f` on `fix/heldout-ipa-benchmark-20261103` (PR #113; subsequent documentation commits follow it).
- **DONE_VERIFIED (input integrity):** `read_tsv()` now rejects duplicate column names, blank header names, and nonblank rows with missing or extra fields. Physically blank lines remain ignored; values are not silently padded, truncated, or rewritten.
- **Regression coverage:** duplicate gold and prediction headers, extra gold fields, and short prediction rows. Test-first RED: [41665707581](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41665707581); focused GREEN after implementation: [41665849910](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41665849910).
- **Scope boundary:** this is TSV/input-integrity hardening only. It does not add IPA labels, change linguistic rules, or establish empirical accuracy. Independent adjudicated gold remains 0 and accuracy remains null.

## Current repository state — 2026-11-03 (post-merge)

- **Mainline integration:** benchmark implementation PR #113 was squash-merged as `c50fc9133f8e7f55b520ac7229c86df2f9b10356`; the handoff/register reconciliation PR #114 was squash-merged as `44b475698c6532b202e06a14622ba57927843176`. No open PRs remained at this checkpoint.
- **Held-out benchmark contract:** gold export preserves `split`, `split_seed`, and `split_version`; adjudicated records without a frozen split fail closed; the scorer defaults to `test`; train/dev/all require explicit diagnostic selection; mixed manifest identities and empty prediction files are rejected.
- **Input integrity:** benchmark TSV headers/row widths, whitespace-only identifiers, duplicate JSON object keys, and non-standard JSON constants are rejected with regression coverage.
- **Post-merge exact-main verification:** The required `verify` workflow passed on the exact post-merge `main` head. It ran the repository data/evidence audit, Python tests, browser-engine tests, canonical web-data regeneration and drift checks, real Chromium tests against the built site, and built-page/relative-asset checks. [workflow](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41707491721).
- **Research boundary:** Independent expert-adjudicated Lao IPA gold remains 0; `data/benchmark/gold.tsv` is header-only; empirical accuracy remains null. Engineering, browser and deployment checks do not establish pronunciation accuracy.

## Current task ledger and blockers

- **DONE_VERIFIED:** deterministic manifest-wide split identity; export/scorer held-out split integrity; strict TSV and JSON input validation; post-merge exact-main engineering verification.
- **PARTIAL:** Lao tone/rhyme interactions, automatic unspaced multi-syllable segmentation, restricted clusters, Pali/Sanskrit and remaining evidence-limited structures still require scoped linguistic evidence and shared Python/browser fixtures.
- **BLOCKED:** Approve the dialect/profile and IPA convention; recruit two qualified independent annotators and a separate adjudicator; prepare rights-cleared source/audio packets and controlled blind intake.
- **TODO:** Manual visual, keyboard, screen-reader, responsive and mobile QA on the deployed site remains TODO.

## Historical checkpoints (retained for audit; superseded by the current state above)



- **DONE_VERIFIED (engineering):** independent IPA corpus schemas, runtime validation, deterministic split/rights gates, source/evidence documentation, and exact-head automated engineering checks are present on the active branch. This is not linguistic validation.
- **PARTIAL:** source-language phonology, IPA conventions, and Ukrainian target adaptation remain bounded by the language-specific evidence matrices and unresolved cases.
- **BLOCKED:** the 30-lexeme blind pilot cannot start until the target variety/profile and IPA convention are approved, two qualified independent annotators and a separate adjudicator are confirmed, rights-cleared source packets are prepared, and the blind intake dry-run passes.
- **TODO:** manual deployed-site visual, keyboard, assistive-technology, and mobile QA.
- **Next actionable human milestone:** resolve the recruitment and convention checklist in [issue #99](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/issues/99) and follow [the controlled acquisition protocol](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/blob/feat/ipa-gold-corpus-20261101-review/docs/ipa-gold-collection-playbook.md).

No local checkout was available for this checkpoint; do not interpret hosted CI as local test execution, expert adjudication, visual QA, or release approval. Preserve the fail-closed pipeline and do not create IPA/gold labels from model output or unsupported spelling inference.



## Methodology source refresh — 2026-11-02

The adopted engineering references were checked against current upstream revisions without importing them as runtime dependencies:

- Superpowers 7.0.1: `obra/superpowers@2ce8aa15d05bd57213e6f746f953aafb7ded7a8b` — explicit plans, true RED/GREEN TDD, systematic debugging, code review, and verification-before-completion. At GREEN, verify the project suite, not only the narrow test that first went red.
- mattpocock/skills current main: `d1478fcb140db0b93c0c8df17bcfd311844749d0` — composable skills, source-backed research, test-first implementation, and two-axis review (spec compliance separately from repository standards).
- Ponytail 5.3.3: `7801d061243d7b753bad0e0b3c057cd250b11755` — codebase/data-flow audit, connected-code review, minimal complete changes, and explicit preservation of security, data integrity, and accessibility.

These references guide the method; project-specific linguistic, provenance, privacy, rights, and fail-closed requirements remain authoritative.

**Methodology refresh commit:** `748b84d7c2af7e26191e5d1e12bf875800148a13` on the active review branch. **Exact-head verification:** [PR verify 41356347659](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41356347659) and [push verify 41356342591](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41356342591) SUCCESS; 144 Python tests, Node/browser suites 50 + 23 + 27 + 7; [Goruut 41356347649](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41356347649) and [external G2P 41356347662](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41356347662) SUCCESS.

## Historical records

The dated entries below are retained as audit history. When a historical status or SHA conflicts with this current checkpoint, the active branch ref, completion register, and exact-head workflow run above are authoritative.

## Lao external G2P mismatch taxonomy — 2026-10-24

- Branch `research/lao-g2p-diagnostic-categories-rebased-20261024` updates the existing comparator instead of adding a parallel runner.
- Categorized pinned run [40121272427](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40121272427): 36 engineering cases, 0 runtime errors, 0/36 exact implementation agreement, independent gold=0, accuracy=null. Categories: 29 tone-suffix-only, 2 offglide-convention, 4 segmental/vowel-sequence, 1 tone+length. Durable report: `data/benchmark/runs/external-g2p-smoke-2026-10-24.json`; artifact ZIP SHA-256 `a2fea18c48e337ce37b070b2da9ff2e5236b51295f80100d2ebae06a4478d4b8`.
- The category labels are heuristic review hints only. Lao tone may be contrastive, so tone-suffix differences are not automatically harmless. Prioritize source-located adjudication of tone convention and the four segmental/vowel-sequence cases.
- Unit tests for the classifier passed on the previous branch head; full current-branch CI and optional comparison are required before merge. No accuracy or engine winner is claimed.
## Historical master handoff snapshot — 2026-10-31

Last reviewed: 2026-10-31
Repository: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System
Baseline branch: `main`
Baseline commit: `2c53e174b2bc36f56b15efe84c350a5941ff0a82` (PR #74 merge commit on `main`)
Work branch: `chore/final-main-head-handoff-20261031` (PR #75)
Current implementation baseline: PR #73 is merged as `0b99fd451507717664a0190dbc3bcfb7069ce15c`; PR #74's hygiene/handoff reconciliation is merged as `2c53e174b2bc36f56b15efe84c350a5941ff0a82`. PR #74 exact-head verification [41190649502](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190649502) passed on `bc886e2ae97a41e0e473fbbd41ec8dc6d37875f6` with the same 196-test suite. Post-merge `main` verification and Pages deployment after PR #73 remain unconfirmed; see `LAO-POSTMERGE-VERIFY-001`.

## Status vocabulary
Use: `TODO`, `IN_PROGRESS`, `PARTIAL`, `BLOCKED`, `DONE_VERIFIED`, `DEFERRED`, `NOT_APPLICABLE`. `PARTIAL` means implementation exists but at least one acceptance criterion remains open.
Do not mark code changes `DONE_VERIFIED` until the current commit's relevant checks have actually passed.

## Current audit summary

The project has separate Python and browser engines, canonical Lao consonant/vowel/coda/tone registries, Ukrainian correspondences, source/claim CSVs, regression suites, and methodology/limitations/audit documentation. Current main includes the source-aware romanization mode, Ukrainian `/ʃt͡ʃ/ → щ` mapping, vertical service layout, and public research-status reconciliation. PR #73 is merged to main at `0b99fd451507717664a0190dbc3bcfb7069ce15c`; PR #74's documentation/test-hygiene update is merged at `2c53e174b2bc36f56b15efe84c350a5941ff0a82`. PR #73's exact PR-head run [41190329422](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190329422) and PR #74's exact-head run [41190649502](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190649502) both passed 196 deterministic tests and the repository audit/build gates. The prior exact-main run [41188910015](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41188910015) and prior Pages deployment [41188708689](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41188708689) predate PR #73. Post-merge verification for the new main head remains unconfirmed.

Audit found and fixed: (1) Python vowel-pattern precedence; (2) parser warnings incorrectly coexisting with an `ESTABLISHED` status; (3) missing Python structures for short /o/ in closed syllables and standalone ຽ; (4) a browser segmentation tie where `ກົວະ` was split as `ກົ|ວະ`; (5) missing closed-coda constraints for the short A2 and AWW_SHORT_ALT spelling forms. Shared fixtures are consumed by both engines. Full Python, browser, build, data regeneration, reproducibility and built-page checks passed for the 36-case vowel fixture suite in [run 39484094983](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39484094983). The tone/rhyme correction then passed the final PR-head workflow [41190329422](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190329422): Python 97, browser 47, romanization 19, syllable crosswalk 27, web layout 6, audit, build, generated-data reproducibility and built-page/asset checks. The shared fixtures are engineering regression cases, not an independently adjudicated gold corpus.

## Agent methodology and repository hygiene — 2026-10-31

- Added root `AGENTS.md` as the project-specific entry point for future coding agents. It preserves this handoff as the canonical execution register and distills selected practices from Superpowers, Matt Pocock's engineering skills, and Ponytail. The external repositories are linked at pinned commits; their files are not copied into this repository and no plugin/runtime dependency was added.
- The current ChatGPT environment already exposes Superpowers skills. The other two repositories were located and their relevant source instructions were read through GitHub. This is method adoption, not an installation of third-party runtime code.
- A Ponytail-style dependency audit found that both CI workflows ran `npm install` although `package.json` had no runtime or development dependencies and the test/build scripts use Node built-ins plus Python. The empty `devDependencies` and no-op `prepare` entries, plus both no-op install steps, are removed. The verify workflow's checkout/setup-python/setup-node actions are also aligned to v5/v6/v5, matching the already-updated Pages workflow and avoiding the Node 20 deprecation warning seen on the first PR run. Exact-head CI must verify the resulting dependency-free, Node 24-compatible workflow before this task is closed.
- GitHub inventory at this checkpoint: 71 branches including `main` and this new work branch; 69 historical PRs, none open, 58 merged and 11 closed without merge. The 69 pre-existing non-main branches were compared with current `main`. The unmerged PRs were confirmed as superseded, duplicates, or temporary validation work: #42 by #43; #33 by #34; #32/#30/#29/#25 by the merged gold-provenance chain (#31 and follow-up #34); #27 by #28; #23 by #26; #21 by #22; #3 by the finalized web implementation; and #4 was temporary CI validation only. No unique code was ported from these stale-base branches. All existing branches were preserved; no branch was deleted or force-updated.
- The API-backed GitHub workflow was used because this execution environment has no local repository checkout and its container has no outbound network. Consequently, local `git` and test commands could not be run here; the exact PR-head GitHub Actions run is the verification gate.


## Pages action runtime follow-up — 2026-10-31

- The successful Pages run 41188440580 emitted Node 20 deprecation warnings from the nested upload-artifact action and deploy-pages action, although both jobs passed.
- Official upstream metadata confirms upload-pages-artifact v5 uses upload-artifact v7 (node24), and deploy-pages v5 declares node24. The Pages workflow now references upload-pages-artifact@v5 and deploy-pages@v5.
- Exact Pages build/deploy verification is required before this task is closed. This is CI maintenance only and does not alter site content or linguistic behavior.


## Pages action runtime follow-up — verified 2026-10-31

- PR #72 merged as `649973f320a8eb0e6cf2d927c9b90add5cdcdd68`, upgrading `actions/upload-pages-artifact@v5` and `actions/deploy-pages@v5` after the prior Pages run exposed nested Node 20 warnings.
- Official upstream metadata was checked at the pinned release tags: upload-pages-artifact v5.0.0 invokes upload-artifact v7.0.0 (`runs.using: node24`); deploy-pages v5.0.1 also declares `runs.using: node24`.
- Exact-main verify [41188708711](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41188708711) passed. Pages build and deploy [41188708689](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41188708689) passed; no Node 20 action-runtime warning appears in the Pages logs. npm CLI still emits a separate non-fatal `DEP0040` punycode warning.
- No site content or linguistic behavior changed. This closes CI action runtime maintenance only; it does not close manual visual QA or linguistic evidence gates.

## Execution register

| ID | Priority | Status | Scope / evidence | Acceptance criteria / dependencies |
|---|---|---|---|---|
| LAO-AUD-001 | P0 | DONE_VERIFIED | Repository tree and key Python/browser engines, registries, tests, workflows, audit/methodology/limitations docs inspected on 2026-10-20 | Current tracked files and key modules identified; no claim that every row of every registry has been scientifically adjudicated |
| LAO-PY-001 | P0 | DONE_VERIFIED | `src/lao_ukrainian/parser.py`; generic empty-suffix patterns could precede specific vowel patterns | Python tests and new regression tests passed at code commit `3695815dfbc3f48d8bd6a4e4395aa46f44e8e5e3`; run [39482443085](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39482443085) |
| LAO-PY-002 | P0 | DONE_VERIFIED | `tests/test_structural_vowels.py`; added OE, OEE and IA_LONG precedence regressions | New tests and full Python + JS + build/reproducibility workflow passed at code commit `3695815dfbc3f48d8bd6a4e4395aa46f44e8e5e3`; run [39482443085](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39482443085) |
| LAO-STATUS-001 | P0 | DONE_VERIFIED | `src/lao_ukrainian/core.py` downgrades `ESTABLISHED` when parser warnings exist; regression test in `tests/test_core.py` | CI run [39482633937](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39482633937) passed for test commit `ca0e8d39493bad65918e39e13ba79776438ac0b1` |
| LAO-RESULT-002 | P0 | DONE_VERIFIED | PR #53 merged as `58385a0f36953c970d936123cb67192600510067`; incomplete short-vowel syllables now withhold IPA, Ukrainian candidates/output, tone and contour; Python/browser share `tests/fixtures/tone_contour_cases.json`. Exact-head test run [40221383984](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40221383984) passed. | This closes a result-contract integrity gap only. It does not adjudicate the missing-coda phonetics or establish acoustic tone contours; independent gold remains 0. |
| LAO-PARSER-001 | P0 | IN_PROGRESS | PR #40 merged the strict coda-final-grapheme guard; PR #43 then aligned Python/browser handling of unconsumed material before a preposed vowel and closed a segmentation bypass that could rescue a substring from malformed `xເເກ` input. The whole malformed token now remains unresolved, with IPA and Ukrainian output withheld. | Exact-head CI [40208462464](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40208462464) passed Python and browser tests after the regression was corrected; PR #43 merged as `0336419ad612072b61e12b9e92b6bb6b67ff9284`. Differential corpus and source-level coda review remain open. |
| LAO-TONE-001 | P0 | IN_PROGRESS | Tone rules are explicitly scoped to a Vientiane-oriented reference matrix and link to `CLM-LAO-VIENTIANE-TONE-MATRIX`; PR #46 merged as `4a01b1bf37ee0fae6579430a3ada33680e4debb9`. Exact-head CI [40209554020](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40209554020) passed rule-ID, enum, claim/source linkage and unique-winner tests across the declared class × live/dead × length × mark combinations. | Source-level review of examples and dialect scope remains required; distinguish phonological tone categories from measured surface contours. Contract coverage is not acoustic validation. |
| LAO-TONE-MARK-DOMAIN-001 | P0 | DONE_VERIFIED | PR #73 merged to `main` as `0b99fd451507717664a0190dbc3bcfb7069ce15c`; final PR-head run [41190329422](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190329422) passed Python 97, browser 47, integration 19, syllable 27, layout 6, audit, build and generated-data reproducibility. | This closes the marked-syllable selector domain and rare-mark implementation contract only. Broader tone-category/source adjudication and empirical contour validation remain under LAO-TONE-001. |
| LAO-POSTMERGE-VERIFY-001 | P1 | BLOCKED | PR #73 is merged, and exact PR-head verification [41190329422](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190329422) passed. The available GitHub connector's workflow-run endpoint only returns PR-triggered runs; the post-merge `push` run IDs and Pages deployment run could not be retrieved. Firecrawl also returned an insufficient-credits error, so no external-page fetch was possible. | Verify exact `main` commit `2c53e174b2bc36f56b15efe84c350a5941ff0a82` on the `verify` workflow, verify Pages build+deploy after PR #73, and inspect the public pages. Do not infer success from PR CI or the previous Pages deployment. |
| LAO-VOWEL-001 | P0 | IN_PROGRESS | Inventory has 34 vowel IDs in `vowels.csv`, 21 generalized rows in `vowel_structures.csv`, and separate Python/JS pattern logic; the CSVs do not encode all parser spellings (e.g. several alternative UO spellings and explicit onset placeholders) | Reconcile registry, structures and both parsers; source each pattern; add full positive/negative fixture coverage; do not infer evidence from implementation output |
| LAO-CODA-001 | P0 | IN_PROGRESS | `data/lao/codas.csv`, `data/lao/consonants.csv`; Python coda detection requires the last grapheme; `tests/fixtures/coda_cases.json` covers 9 currently registered final graphemes | Shared Python/browser coda fixtures and invalid-final test pass CI; still requires source-level review of the coda inventory and exhaustive invalid-final variants |
| LAO-CLUSTER-001 | P0 | DONE_VERIFIED | `data/lao/onset_clusters.csv` registers 11 spellings for eight labialized IPA values; Python/browser parse them through the IPA boundary. High-class `ຫ` digraphs work after preposed vowels; rounded clusters and overlapping `Cວາ` analyses fail closed. PR #77 exact-head CI 41210220456 passed 206 tests and all build/data checks. | Dedicated grammar/tests for valid clusters, high-class silent digraphs and boundary ambiguities |
| LAO-TONE-MARK-ORDER-001 | DONE_VERIFIED | Source-backed Python/browser validation and shared fixture added; malformed order withholds IPA, tone and target. Test-first RED [41208426712] followed by exact-head CI [41208764334] passed: Python 99, browser 48, romanization 19, syllable crosswalk 27, web layout 6; audit, build, generated-data reproducibility and built-page checks passed. |
| LAO-UNICODE-001 | P1 | IN_PROGRESS | Python and browser now reject C0 controls other than explicit line whitespace, DEL U+007F and C1 U+0080–U+009F; tests cover DEL/C1 and preserve CRLF. PR #44 merged as `5353e737a8e47136fc1442a695dbd2b5724cdfc1`; exact-head CI [40208623562](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40208623562) passed. | Complete malformed-mark, normalization, mixed-script and status/output parity matrix; keep unsupported characters visible and never infer pronunciation from Unicode recognition alone. |
| LAO-UKR-001 | P1 | PARTIAL | `data/lao/ukrainian_correspondences.csv`, `src/lao_ukrainian/target.py`, `tests/test_target.py`, `tests/fixtures/target_output_cases.json` | The IPA adapter and browser mirror preserve aspiration, /h/ vs /ɡ/ vs /x/, postalveolar fricatives, affricates, palatalization and the Ukrainian /ʃt͡ʃ/→щ sequence. Remaining acceptance: independent expert review of all target choices and a broader adjudicated IPA target corpus. |
| LAO-UA-SHCH-001 | P1 | DONE_VERIFIED | data/lao/ukrainian_correspondences.csv maps exact /ʃt͡ʃ/ to щ; Python longest-match adapter and generated browser correspondence map consume the same canonical row. Source claim CLM-UA-SHCH-SEQUENCE cites the Encyclopedia of Modern Ukraine and the Journal of the IPA. | Test-first regression observed шча instead of щ before implementation; exact-head CI [41140937597](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41140937597) passed Python 94, browser 47, integration 19, syllable crosswalk 27, layout 5, audit (70 UA mappings, 22 sources, 45 claims), build and generated-data reproducibility. |
| LAO-CORPUS-001 | P0 | BLOCKED | No expert-adjudicated Lao IPA gold corpus exists; independent gold count remains 0 and accuracy is null. The repository cannot manufacture this evidence from its own regression fixtures or from another engine's output. | Requires a licensed/source-attributed corpus, explicit dialect and IPA conventions, a qualified Lao phonetics reviewer, adjudicated layer-by-layer expected outputs, and a declared denominator. |
| LAO-G2P-001 | P1 | DONE_VERIFIED | Pinned lao2ipa==1.0.0 workflow [40092430175](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40092430175) completed; artifact inspected: 36 cases, 0 runtime errors, 0 external fixture matches and 0 exact cross-engine matches; verification suite [40092430173](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40092430173) passed | Preserve the diagnostic artifact and manually classify output conventions; do not interpret engineering-fixture disagreement as accuracy. Accuracy remains blocked by LAO-CORPUS-001 |
| LAO-G2P-002 | P1 | DONE_VERIFIED | Schema-v3 metric hardening verified in [workflow 40093370619](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40093370619); artifact inspected and no ambiguous exact_match_rate key remains | Report includes implementation_agreement_rate, independent_gold_count=0, accuracy=null, score_status=NOT_SCORED_NO_INDEPENDENT_GOLD; verification suite [40093370613](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40093370613) passed || LAO-EVIDENCE-001 | P1 | PARTIAL | Evidence registries now include CLDR, BGN/PCGN, Ukrainian щ and source-aware romanization claims; audit script resolves all source IDs. | Rule-by-rule exact passage/page/section review, conflict handling, dialect scope and licensing/redistribution checks remain open. |
| LAO-STATUS-PUBLIC-001 | P1 | DONE_VERIFIED | Public `index.html` and `system.html` now report the 2026-10-31 merged implementation, correct the supported-subset wording for ໜ/ໝ, state the exact `/ʃt͡ʃ/ → щ` target sequence, link exact-main CI/Pages evidence, and keep gold=0/accuracy=null explicit. TDD red run [41183451808](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183451808) failed on the stale copy as expected; exact-head run [41183689662](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183689662) passed Python 94, browser engine 47, romanization integration 19, syllable crosswalk 27, web layout 6, audit, harness syntax/CLI, build, generated-data reproducibility and built-page/asset checks. | Public research claims match merged implementation and evidence without overstating linguistic validation; automated regression protects the status text. |
| LAO-DOCS-001 | P1 | PARTIAL | README, methodology, limitations, validation, final audit and handoff now reflect the merged source-aware romanization mode and exact-head CI. | Full scientific source audit, expert review and visual QA must be completed before publication-grade documentation status. |
| LAO-RELEASE-001 | P2 | DEFERRED | `CITATION.cff` and MIT `LICENSE` are present; no tag or archive was created. | Release publication remains deferred until P0 linguistic evidence gates are closed and the owner explicitly authorizes publication. |
| LAO-AGENT-WORKFLOW-001 | P1 | DONE_VERIFIED | Root `AGENTS.md` links pinned Superpowers, Matt Pocock and Ponytail source commits and records project-specific linguistic, testing, branch and evidence invariants. Exact PR-head verification [41188217991](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41188217991) passed on `e2b0effdfb2091a3f9ca1450d32b6f0e110d29ba`. | Method references are pinned and synthesized rather than copied; guidance complements the existing canonical handoff. |
| LAO-CI-DEPS-001 | P2 | DONE_VERIFIED | Removed empty npm dependency metadata, no-op `prepare`, and both no-op `npm install` steps; aligned verify action versions to Pages (checkout v5, setup-python v6, setup-node v5). Exact PR-head run [41188217991](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41188217991) passed without npm installs or Node 20 action-runtime warnings; generated data remained reproducible. | No JS dependency installation is needed for the current built-in Node test runner and Python build. A separate npm CLI `DEP0040` warning remains non-fatal and is not attributed to project code by the available log. |
| LAO-PAGES-ACTIONS-001 | P2 | DONE_VERIFIED | PR #72 merged as `649973f320a8eb0e6cf2d927c9b90add5cdcdd68`; Pages run [41188708689](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41188708689) passed build and deploy using `upload-pages-artifact@v5` and `deploy-pages@v5`. Logs contain no Node 20 action-runtime deprecation warning. | Exact main Pages build and deploy passed. A separate npm CLI `DEP0040` warning remains non-fatal. |
| LAO-DEPLOY-001 | P1 | DONE_VERIFIED | Main commit `649973f320a8eb0e6cf2d927c9b90add5cdcdd68` passed Pages build and deploy in [run 41188708689](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41188708689); the Pages actions now use Node 24-compatible v5 majors. | Workflow and deployment artifact checks passed. Manual visual/browser and keyboard review remain under LAO-UI-001; deployment is not phonetic validation. |
| LAO-UI-001 | P1 | IN_PROGRESS | UI PRs #61–#64 and the romanization selector in PR #65 are merged and deployed; responsive and accessibility assertions pass CI. | Complete actual visual QA with screenshots at 1440px, 768px and 390px, keyboard-only interaction review and copy-flow verification in a real browser; do not mark complete from CI alone. |
| LAO-ROM-UA-001 | P1 | DONE_VERIFIED | PR #65 merged to main as `b2e1187629829b4242aa2430a9901d264910eea1`; exact-head main verification [41142746494](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41142746494) passed. The source-aware romanization branch validates onset, source vowel ID and supported coda against the CLDR/BGN syllable parse. In addition to kh/th/ph → к'/т'/п' and standalone h → г, it supports the BGN/PCGN silent-hoa rule for ຫງ/ຫຍ/ຫນ/ຫມ/ຫລ/ຫຼ/ຫວ and atomic ໜ/ໝ, preserving the underlying sonorant rather than an audible /h/. Source vowel IDs are extracted from the IPA-first structural parser's `VOWEL:<ID>` rule trace; a nucleus mismatch is withheld. This resolves `kam` using source evidence: ກາມ = A + coda ມ, while ກຳ = AM nucleus, even though both romanize to `kam`; without Lao evidence, `kam` remains ambiguous. `niav` likewise remains ambiguous alone but can be resolved by the source syllable ໜ + IA_LONG + coda ວ. The UI trace now shows source onset, vowel ID and coda plus the romanized parse, and labels the complete source-structure cross-check. New evidence claims/source and tests cover silent nasal ligatures, vowel mismatches and source-resolved ambiguities. | Exact-head CI [41137893545](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41137893545) passed at d0b9a585a3edf2ad0c89ba9f9b10fcbc35aa62e6: audit, Python 92, browser engine 46, romanization integration 19, syllable crosswalk 27, layout 5, external-G2P harness syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks. The tests include source-chain cases ຂາ→kha→к'а, ຮາ→ha→га, ກາຮາ→kaha→кага, ໜຽວ→niav→ніао, ໝາ→ma→ма, and ກາມ vs ກຳ→kam with different source analyses. Manual visual/keyboard QA, expert review of remaining consonant/lexical cases and full CLDR coverage remain separate gates. |

## Coverage matrix (initial; not yet a scientific completeness claim)

| Domain | Current evidence | Coverage judgment | Next action |
|---|---|---|---|
| Unicode/NFC | Python and JS normalization/validation tests | Partial | Add malformed ordering, control, ZWSP and cross-engine parity tests |
| Initial consonant classes | Consonant registry + basic class tests | Partial | Check all modern consonants and class exceptions against independent sources |
| Vowels and length | 34 vowel IDs; 21 generalized structure rows; shared cross-engine fixtures cover the core vowel set and known precedence/segmentation edge cases | Partial; registry-to-Python coverage test and regression fixtures pass CI, but not all spellings have independent source adjudication | Expand negative/alternative spellings and attach exact source passages to each rule |
| Syllable structure | Syllable parser and browser segmentation tests | Partial; no complete lexical segmentation claim | Expand legal/illegal structure corpus and clusters |
| Codas | Shared fixture covers 9 registered final graphemes; tests reject a coda before unconsumed trailing material and reject unregistered final ສ | Partial; shared Python/browser coda fixtures passed CI; phonological inventory still needs independent review | Add broader invalid-final and coda-position cases; reconcile coda registry with the ʔ entry and actual orthographic representation |
| Tone marks | 17-rule Vientiane matrix; all eight marked selectors require `live`; `mai ti`/`mai catawa` are middle-class-only and source-linked to Appen Butler Hill p.14; shared fixture has 37 cases | Selector-domain implementation and Python/browser parity fixture verified in PR #73 exact-head run 41190189983; source-level contour and dialect adjudication remain partial | Continue source-by-source tone-category review and independent acoustic contour validation; do not infer accuracy from selector tests |
| Tone categories | Vientiane-oriented matrix | Partial | Source-level review and independent expected examples |
| Surface tone contours | Contours in data | Not fully empirically verified | Treat contours as descriptive conventions unless supported by phonetic measurements |
| IPA | Generated from graphemic/phonological tables | Partial | Independent expected IPA corpus, segment-by-segment review |
| Ukrainian adaptation | Canonical correspondence table | Partial; project policy, not national standard | Independent review and target-specific examples |
| Exceptions/names | Limitations documented | Incomplete | Add named/loan/ambiguous examples and preserve unresolved statuses |
| Browser/Python parity | Shared vowel fixture has 36 expected-IPA cases; shared tone fixture has 37 cases and is consumed by Python and browser suites | Vowel fixture and tone status/contour/output parity for the declared cases passed PR #73 run [41190189983](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190189983); full lexical status/coda/target-output parity remains unverified | Extend source-adjudicated cross-engine fixtures beyond the bounded declared cases |
| CI/build/deployment | Main verify and Pages deploy both passed for `a001046462de564dd2cb89e9237caa221624163c` in runs [41142874231](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41142874231) and [41142874311](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41142874311) | Engineering and deployment gates verified; no manual visual QA | Perform 1440/768/390px screenshots and keyboard-only browser QA |
| Sources and reproducibility | 23 evidence sources, 47 claims; canonical CSV-to-browser generation and drift checks | Audit and reproducibility checks passed in PR #73 run [41190189983](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190189983); full source-by-source adjudication remains partial | Continue exact passage/page/section review, dialect scope and licensing/redistribution checks |

## Current continuation — 2026-10-30 (interface design)

- Current default-branch baseline: `main` at `08e4d0c0daa8cf7eb758b93a75520d30fa2cd16b`.
- Reused the already-open, directly relevant PR #61 and its branch `design/lao-layout-20261030`, based on the current default branch. No competing PR was merged or closed.
- Latest commit: `21729be93cb5390d2c377d66e4618fd396a4e6b3`. The branch is 10 commits ahead of `main`, 0 behind. PR #61 remains open and mergeable.
- Implemented a Lao-script wordmark and a real `ຂາ → kʰaː → к'а` specimen; retained the established red/blue palette and the romanization → IPA → Ukrainian output order; improved responsive composition, focus/skip navigation, methodology navigation semantics and copy feedback for all three output layers.
- Adapted React Bits micro-interaction principles in native CSS/JavaScript. No React runtime or third-party component source was added because this repository is a vanilla HTML/CSS/JavaScript service.
- Updated `docs/DESIGN-SYSTEM.md` and added CI assertions for the new UI/accessibility contract.
- Verification: GitHub Actions verify run [41110855525](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41110855525) completed successfully for the exact latest commit. The workflow runs Python tests, external-G2P harness syntax/CLI checks, Node/browser engine tests, build/data regeneration, generated-data drift checks and built-page/asset/UI assertions.
- Remaining acceptance gate: visual browser review at 1440px, 768px and 390px, including keyboard-only use and confirmation against a live Pages deployment. A browser screenshot/preview runtime was not available in this session, so the design task remains `IN_PROGRESS`, not `DONE_VERIFIED`.

## Handoff — 2026-10-20

### Inspected
- `docs/PHONOLOGY-AUDIT.md`
- `docs/final-audit.md`
- `docs/validation.md`
- `docs/methodology.md`
- `docs/system-specification.md`
- `docs/limitations.md`
- `src/lao_ukrainian/parser.py`, `phonology.py`, `core.py`, `model.py`, `normalize.py`, `target.py`
- `data/lao/consonants.csv`, `vowels.csv`, `codas.csv`, `tone_rules.csv`
- `tests/test_core.py`, `tests/test_unicode.py`, `tests/test_structural_vowels.py`
- `web/engine.js`, `web/engine.test.js`
- `.github/workflows/verify.yml`

### Changes made on work branch
- `src/lao_ukrainian/parser.py`: sorts structural vowel patterns by specificity; added missing standalone short-/o/ pattern (`ົ`) and standalone long IA sign (`ຽ`); marks A2 and AWW_SHORT_ALT without a coda as evidence-limited; only accepts a coda if it is the last remaining grapheme.
- `src/lao_ukrainian/core.py` and `tests/test_core.py`: analyses with parser warnings are downgraded from `ESTABLISHED`.
- `web/engine.js`: equal-score segmentation now prefers fewer fragments, fixing a demonstrated complex-vowel split; A2 and AWW_SHORT_ALT spellings without a coda are flagged and not treated as complete. Browser test rejects a parsed coda when trailing material remains.
- `tests/fixtures/vowel_precedence_cases.json`: 36 shared expected-IPA regression cases; explicitly labelled as engineering fixtures, not a gold corpus.
- `tests/test_structural_vowels.py` and `web/engine.test.js`: consume the shared fixture and assert one-syllable boundaries and expected IPA.
- `data/lao/vowel_structures.csv`: corrected short/long IA, UA and UO labels and /aw/ IPA; added explicit long-form rows.
- `data/evidence/sources.csv` and `data/evidence/claims.csv`: added Ishida's Lao Orthography Notes and source-linked claims for OE, short O, IA, UA, UO, /aw/, /am/, long /ɔː/, and short-vowel closed-syllable constraints. Exact source-passage review for every vowel row remains open.

### Commands and results
- Repository and current branch were inspected through the GitHub connector; tests were run by the repository's GitHub Actions workflow, not locally.
- CI for the 36-case shared fixture commit [39484094983](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39484094983) passed all steps: Python tests, browser engine tests, build/data regeneration, reproducibility and built-page checks.
- Two earlier fixture-expansion CI runs failed because the browser segmentation algorithm preferred a split parse on a tie. The issue was reproduced from logs, fixed in `web/engine.js`, and the expanded fixture suite then passed. Keep this failure/fix in the audit trail; do not report those earlier runs as green.
- CI run [39484690202](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39484690202) passed Python tests, browser tests, data regeneration, reproducibility and built-page checks for the coda-position regression using malformed trailing material `ກາງເ`. An earlier test using `ກາງະ` failed because the browser could validly segment it as separate syllables; the fixture was changed to avoid that ambiguity.\n- Added `tests/fixtures/coda_cases.json` for 9 registered coda graphemes and made both engines consume it; also added a negative test for unregistered final ສ. The Python and browser fixture commits passed runs [39484867250](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39484867250) and [39484876447](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39484876447). This does not independently validate the phonological coda inventory.

### Open scientific questions
- Complete coverage of the Lao vowel inventory and orthographic combinations.
- Exact scope and conditions for tone-mark rules, including restricted marks.
- Initial clusters, silent high-class sequences, and syllable boundaries.
- Whether current tone contour labels represent phonological categories or measured phonetic realizations.
- Independent verification of Ukrainian output mappings.
- Lack of a versioned, expert-adjudicated gold corpus.

### Blockers
- Full local execution was unavailable through the connected GitHub interface; use the branch CI as the immediate execution environment.
- Scientific completion is blocked on rule-by-rule source verification and an independent corpus, not on documentation volume.

### One next step
Check CI for the current handoff commit. Continue LAO-CODA-001 with additional invalid-final and boundary cases, and investigate why the phonological coda registry includes /ʔ/ while no dedicated final grapheme appears in the current orthographic registry. Then return to LAO-VOWEL-001 for negative/invalid spelling fixtures and exact source-passage audits; next move to the tone-mark cross-product. Do not treat CI success as scientific validation.


## Reconciliation checkpoint — 2026-10-20

- Fresh branch inventory confirmed `main` at `763b67892838929ef7ca46d6f540cf21d66fc4e5` and the work branch at `15848394978243e3b17e595cc3623f2ef0984231` before the latest test/documentation commits. The work branch was 50 commits ahead and 0 behind; the compare view showed 12 changed files. Do not merge the whole branch by name alone; review the file diff and CI first.
- Current branch additions: `docs/vowel-template-coverage.md` lists all 41 Python `STRUCTURES` templates; `tests/test_structural_vowels.py` now includes a generated positive and near-miss negative control for each template plus 11 near-neighbour contrasts and malformed-material controls.
- First generated negative-control attempt failed on five empty-suffix templates because those forms are valid by definition. The test was corrected to substitute a different preposed vowel sign for empty-suffix templates. The corrected commits are `62e08a25698b8fd8ba4c8317947a8e0ae1c415c6` and `5b422b0b51bd3fd59cb58508b946246ed33abbb1`; their CI runs were queued at handoff update time. Do not mark the new per-template test gate verified until the newest run completes successfully.
- `src/lao_ukrainian/target.py` confirms the Python target adapter consumes phonemic IPA and maps it through the canonical correspondence registry. The browser engine also builds IPA first and calls `mapIpa`; it is a separate implementation, not a hidden Ukrainian-only direct mapping. Methodology documents this as a project-level practical correspondence system, not an official Ukrainian national standard.
- `CITATION.cff` is present and declares MIT; `LICENSE` is MIT. Existing `docs/methodology.md` documents the IPA-first pipeline. `docs/validation.md` on main is stale: it says the updated branch could not be freshly run. Replace that historical note only after CI is confirmed, and never report a corpus accuracy percentage without an independently adjudicated gold corpus.
- Independent corpus/G2P comparison remains NOT VERIFIED. No external G2P was adopted in this checkpoint; any future comparison must first establish supported dialect, phonemic vs phonetic IPA convention, licensing, and redistribution conditions.
- Remaining risk: the browser matcher duplicates Python logic rather than importing a shared declarative matcher. Shared expected-IPA fixtures help consistency but cannot independently establish correctness; tone/class rules, initial clusters, Unicode ligatures, segmentation and conventional names still need separate evidence and tests.


## PR and external comparator update — 2026-10-20

- Opened review PR [#8](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/8), base `main`, head `fix/python-vowel-pattern-priority-20261020`, head commit `df55ba326c8ec80f88fd2163ea12afc3b1215c48`. No merge performed. The PR is 14 changed files; reviewers should inspect the diff and not infer safety from the branch name.
- Full push-triggered CI passed at head `df55ba326c8ec80f88fd2163ea12afc3b1215c48` in [run 39487919164](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39487919164): 45 Python tests, 34 browser tests, browser-data regeneration, reproducibility and built-page/asset checks. PR-triggered run [39487973350](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39487973350) was queued at this update.
- Relevant sibling branches were compared too: `fix/lao-vowel-ia-segmentation-20261009`, `fix/lao-multisyllable-h-to-h-20261009`, and `audit/finalize-research-grade` are diverged from current `main`; none was merged. Their diffs include older web/target/docs changes and are not a safer direct integration base than the branch being reviewed against live `main`.
- External comparator candidate: [`lao2ipa` 1.0.0](https://github.com/byu-matrix-lab/lao2ipa), also listed on [PyPI](https://pypi.org/project/lao2ipa/1.0.0/). Its published metadata states Apache-2.0 and an IPA output mode; its README specifically flags tone assignment and vowel clusters as heuristic areas. This is suitable as an independent *candidate implementation*, not a gold standard. The runtime could not be fetched/executed in the current environment (network resolution/download unavailable), so no output-to-output comparison is claimed. Next valid step is to run it in a network-enabled reproducible environment against a frozen corpus and report disagreements, not majority-vote them away.
- Do not merge until the PR check is green and a reviewer has considered the independent comparator/corpus limitation. Existing green CI establishes deterministic engineering consistency, not phonological truth.


## Handoff update — external G2P harness added (2026-10-20)

- PR: [#8](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/8), still open and unmerged.
- Independent-comparison tracking: [issue #9](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/issues/9).
- Added `scripts/compare_external_g2p.py` and `docs/independent-g2p-comparison.md`. The harness calls the documented `lao2ipa.transliterate(..., output="ipa")` API, captures per-case output, normalizes to NFC only, and writes JSON. Phonological mismatches remain review data; runtime failures are surfaced separately.
- Updated `docs/validation.md` to record the current green run and the status of the independent comparator.
- Latest completed full CI before the validation-doc-only commit: [run 39489040363](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39489040363), head `afa168c19a60d5d8efce24f0ebeae47246897eb0`; passed Python, browser, regeneration, reproducibility, and build/asset checks.
- The comparison harness has **not** been run against the external package in this environment. No comparison rate or independent accuracy claim exists. Run the documented command in a network-enabled clean environment, preserve the JSON artifact, and manually review every mismatch.
- Latest commits after the cited run are documentation-only. Verify CI on the current branch head before claiming current-head green or merging.


## Execution checkpoint — 2026-10-21

### Reconciled branch and PR state

- `main` baseline remains `763b67892838929ef7ca46d6f540cf21d66fc4e5`.
- PR [#8](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/8) remains open and unmerged. Its current head at audit time is `04c54bb7d27c3bccc268a7dbca2b037b84e9a9f7`; comparison with `main` reports 63 commits ahead, 0 behind, and 17 changed files. Do not merge blindly; review the complete PR diff.
- The named branch `fix/python-vowel-pattern-priority-20261020` exists. The PR is the reviewable workstream for its relevant changes; preserve sibling branches unless a fresh diff proves their unique work is needed.
- Current-head PR workflow run [39489155729](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39489155729) completed successfully. The repository's documented workflow verifies Python tests (45), browser tests (34), canonical browser-data generation, generated-data reproducibility, and static built-page/relative-asset checks. These results are CI evidence for the recorded head, not a local rerun or linguistic accuracy evidence.
- Local clone/test execution was attempted but blocked before checkout because this environment could not resolve `github.com`. No local command results are claimed.

### Task ledger reconciliation

| ID | Status | Current evidence / remaining acceptance criterion |
|---|---|---|
| LAO-AUD-001 | DONE_VERIFIED | Current PR file list, baseline comparison, existing matrices, validation/limitations/implementation docs, evidence registries, parser, target adapter, phonology, audit/generator scripts and Pages workflow inspected. This is not an exhaustive expert review of every registry row. |
| LAO-PY-001 | DONE_VERIFIED | Specific vowel-pattern matching precedes generic empty-suffix patterns; current-head CI is green. |
| LAO-PY-002 | DONE_VERIFIED | 41 Python structures have positive/negative synthetic controls; 36 shared vowel cases are consumed by Python and browser tests. Fixtures remain regression controls, not gold data. |
| LAO-STATUS-001 | DONE_VERIFIED | Parser warnings downgrade result status; covered by regression tests and current-head CI. |
| LAO-PARSER-001 | PARTIAL | Coda must be the final remaining grapheme; malformed trailing material is tested. Broader lexical segmentation and source-backed syllable boundaries remain unverified. |
| LAO-VOWEL-001 | PARTIAL | Structure registry and parser tests expanded; source claims added. Exact source-passage verification for every spelling, carrier context, ຳ/Niggahita variants, and alternative forms remains open. |
| LAO-CODA-001 | PARTIAL | Shared fixtures cover nine registered coda graphemes and reject an unregistered final. Independently verify the inventory and resolve the documented glottal-stop/orthographic representation question. |
| LAO-TONE-001 | IN_PROGRESS | Added `tests/test_tone_rule_registry.py`: unique selector keys, declared field values, reachability of all 17 rules, and conservative fallback for an unlisted class/mark combination. CI passes. Still requires the full onset-class × live/dead × quantity × tone-mark cross-product, source-by-source audit, restricted-mark review, and contour-convention review. |
| LAO-G2P-DIFF-001 | PARTIAL | Optional `lao2ipa` 1.0.0 comparison ran on 37 vowel-precedence controls (run 41210220450; artifact 13045313856). It produced 31 tone-stripped diagnostic agreements and six non-tone differences; no independent gold exists and accuracy remains null. Review the six cases against primary sources before changing rules. |
| LAO-CLUSTER-001 | DONE_VERIFIED | Eleven orthographic forms for eight labialized onsets are registered; Python/browser share the IPA-first parser behavior. Rounded nuclei are rejected, `Cວາ` overlap is withheld, and preposed-vowel/high-class digraph handling is tested. Exact-head CI 41210220456 passed. Ukrainian target mapping for `ʷ` remains tracked under LAO-UKR-001. |
| LAO-UNICODE-001 | IN_PROGRESS | Python/browser CRLF behavior is aligned; tests reject unsupported C0 controls and U+200B in both runtimes. Tone-mark storage-order validation is DONE_VERIFIED in both runtimes (PR #76 exact-head run 41208764334); full format-control inventory and broader analysis parity remain open. |
| LAO-UKR-001 | PARTIAL | Python target.py and browser engine both map from the canonical IPA correspondence registry; shared target fixtures and direct consonant-policy tests cover the implemented subset. The target policy remains project-specific and needs independent expert review and broader adjudicated coverage. |
| LAO-EVIDENCE-001 | PARTIAL | Claims and sources were expanded for vowel families; exact passage/page/section locators and conflict/dialect scope must be checked rule by rule. |
| LAO-CORPUS-001 | BLOCKED | No versioned independently adjudicated Lao gold corpus. Acceptance requires a licensed/source-attributed corpus, explicit dialect and IPA conventions, denominator, expert adjudication and reproducible layer-level expected outputs. |
| LAO-DEPLOY-001 | DONE_VERIFIED | GitHub Pages deployment of merged commit `007c6a7e0bce0ca72cda3ddda3054c69492ca3b8` succeeded in [run 39597989697](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39597989697). Workflow reported `https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/` as the environment URL. This verifies the Pages deployment job; direct HTTP fetch from this session was blocked by DNS resolution failure. |
| LAO-DOCS-001 | PARTIAL | Validation, limitations, vowel coverage, comparison protocol and this handoff describe known status. Complete source audit and tone/cluster/corpus work before publication claims. |
| LAO-RELEASE-001 | DEFERRED | Do not tag/publish while P0 evidence and corpus gates remain open. Existing MIT metadata/license are not a substitute for phonological validation. |

### Commands and results actually available

- `git clone https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System.git`: BLOCKED — DNS resolution failure for `github.com` before checkout.
- Repository-defined `python scripts/audit.py`, `PYTHONPATH=src python -m unittest discover -s tests -v`, `npm test`, `npm run build`, and generated-file drift check: NOT RUN locally in this session.
- CI run [39489155729](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39489155729): PASS at recorded head; 45 Python tests, 34 browser tests, data regeneration, reproducibility and built-page checks as documented in `docs/validation.md`.
- External comparison `lao2ipa==1.0.0`: NOT RUN; dependency/network access unavailable. Do not report a match rate.
- GitHub Pages deployment: PASS — [run 39597989697](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39597989697), deploy job completed successfully and emitted the live environment URL.

### Release-readiness conclusion

Status remains **research MVP / partial prototype**, not research-complete or release-ready. Deterministic engineering CI is green at the recorded PR head. The main blockers are independent source adjudication of vowel/tone/cluster rules, broader lexical and syllable controls, external comparison, a versioned expert-adjudicated gold corpus, and explicit Pages deployment evidence. No empirical accuracy percentage is justified.


## Execution checkpoint — 2026-10-21 (continued)

### Tone-rule engineering coverage

- Added `tests/test_tone_rule_registry.py` on the existing work branch; no parallel phonology implementation was introduced.
- The tests assert unique rule IDs and exact selector keys, valid registry field values, reachability of all 17 declared tone rules through `determine_tone`, conservative fallback for an unlisted combination, and all 60 onset-class × live/dead × vowel-quantity × tone-mark selector combinations.
- CI run [39570205114](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39570205114) passed at code commit `4b06606fb7db474a68734396752bcb0e32352398`: Python **50 passed**, browser **34 passed**, optional comparator harness syntax/CLI check passed, browser-data regeneration/reproducibility passed, and built-page/relative-asset checks passed.
- Validation documentation was updated in commit `5ece54d0967afc05cd6415c5ec0f0811857e9a10` to record the verified 50/34 results. This handoff update itself is a later documentation commit and needs its own CI result before the final branch head can be called verified.
- These tests validate rule-table integrity and selector behavior only. They do not establish that the recorded tone categories or contours are linguistically correct.
- The tone audit remains `IN_PROGRESS`: next acceptance work is rule-by-rule primary-source verification, scrutiny of restricted marks and contour conventions, and independent expected examples. The code cross-product is now covered; it is not a scientific cross-product adjudication. Do not infer source correctness from a self-consistent registry.


## Execution checkpoint — 2026-10-21 (Unicode validation)

- Fixed a Python/browser input-validation mismatch: Python previously rejected carriage return while the browser explicitly accepted it as line whitespace. `src/lao_ukrainian/normalize.py` now permits CR alongside LF and tab.
- Added Python tests for CRLF acceptance, rejection of another C0 control, and rejection of U+200B. Added browser regressions confirming CRLF input is accepted as whitespace and U+200B is rejected rather than silently removed.
- CI run [39570439908](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39570439908) passed at code commit `04f60bfa4fe015307899b889fbafcc77963876f9`: Python **53 passed**, browser **36 passed**, optional comparator harness syntax/CLI check passed, generated-data reproducibility passed, and built-page/relative-asset checks passed.
- Updated `docs/unicode.md` and `docs/validation.md` to describe the behavior and evidence. The handoff itself is being updated after the code-head run; its new documentation commit still needs its own CI result.
- Scope limitation: this is a targeted parity repair, not full Unicode conformance. Malformed combining-mark order, format-control policy, and complete cross-engine behavior remain open.


## Evidence-source spot check — tone references (2026-10-21)

- Opened Richard Ishida's [Lao Orthography Notes](https://r12a.github.io/scripts/laoo/lo), updated 2026-04-28. Its tone discussion says published descriptions of Vientiane tones differ, shows three comparison tables (including different assignments/labels), states that tone marks are normally used only on open syllables, and identifies two marks as restricted to one consonant class. This supports keeping the implementation explicitly dialect-/analysis-scoped; it does not by itself validate every project rule.
- The current `SRC-SEASITE` URL (`https://seasite.niu.edu/lao/`) rendered only a frames-required landing page in this source check, so the exact chart passage used by the implementation was not independently inspectable from that URL. The source registry needs a direct, stable chart/page or a more precise bibliographic locator before that reference can satisfy rule-by-rule evidence acceptance.
- Follow-up for `LAO-TONE-001` / `LAO-EVIDENCE-001`: audit the exact mapping of high/middle/low classes to the selected table; verify tone-mark restrictions in the source's actual rule environment; distinguish tone-category labels from measured contour notation; and record why the chosen Vientiane-oriented model is preferred where the cited tables disagree. Do not silently normalize away those disagreements.


## Execution checkpoint — 2026-10-21 (IPA target boundary)

- Added `tests/fixtures/target_output_cases.json` with nine shared cases covering aspirated onset adaptation, /ŋ/, checked codas, open/closed /uːə/, medial /ɔː/, vowel-carrier behavior, and standalone ຽ in ວຽງ. Each fixture records both expected phonemic IPA and the project-defined Ukrainian output.
- Added Python and browser tests that consume the same fixture. This verifies that the IPA-first boundary is exercised in both runtimes and that both adapters agree on the selected project policy; it does not independently validate Lao pronunciations or make the Ukrainian choices official.
- CI run [39570654272](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39570654272) passed at code commit `cff8f949ae4d26455895c2e9824f43c22bf9981d`: Python **54 passed**, browser **37 passed**, optional comparator harness syntax/CLI passed, generated-data reproducibility passed, and built-page/relative-asset checks passed.
- `docs/validation.md` was updated in commit `0a4f9f0c7f545f406bbe03dc760e103f4a636214`. The subsequent handoff checkpoint at `b1acf1c1d161711fe97e86b9707826ecb0a74c0d` also passed current-head CI in [run 39570806681](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39570806681).
- The target policy remains an independent review task: inspect correspondence choices, ambiguity handling and unsupported IPA segments; do not conflate runtime parity with phonetic correctness.


## Final execution checkpoint — merged and deployed (2026-10-21)

- PR [#8](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/8) was squash-merged into `main`; merge commit: `007c6a7e0bce0ca72cda3ddda3054c69492ca3b8`. The merged PR included the vowel precedence/structural validation work, the shared coda/vowel/target fixtures, tone-rule selector tests, Unicode parity fix, external comparison harness (not executed), and in-place audit/handoff updates.
- Post-merge verification [run 39597989767](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39597989767) passed on `main`.
- The GitHub Pages build and artifact checks passed, then deployment succeeded in [run 39597989697](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/39597989697). The workflow emitted the environment URL `https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/`; `system.html` is published under the same path. Direct HTTP verification from this session could not run because DNS resolution for GitHub Pages failed in the local network, so deployment success is evidenced by the official workflow result rather than a local browser fetch.
- Latest merged code CI evidence: Python **54 passed**, browser **37 passed**, external-G2P harness syntax/CLI passed, canonical browser-data generation and reproducibility passed, built-page/relative-asset checks passed.
- README was updated to link the live pages and to state clearly that the site is a deployed research MVP, not a validated official standard.
- Final status: deployment gate `DONE_VERIFIED`; repository remains **research MVP / partial prototype**, not research-complete or release-ready. Remaining genuine blockers: rule-by-rule primary-source adjudication (especially tones and composite vowels), independent expert-adjudicated gold corpus, actual external `lao2ipa` comparison, broader clusters/segmentation/Unicode edge cases, and independent review of the Ukrainian target policy. No empirical accuracy percentage is claimed.


## Handoff update — reproducible external G2P execution workflow (2026-10-24)

- Added .github/workflows/optional-external-g2p.yml on branch feat/external-g2p-benchmark-harness-2026-10-24. It installs the project and exact comparator version lao2ipa==1.0.0, runs the existing diagnostic harness, and uploads artifacts/external-g2p-comparison.json for 30 days. The workflow is manually dispatchable and also runs when its harness/fixture/workflow changes.
- Added tests/test_external_g2p_harness.py, using the repository's unittest discovery convention. It guards NFC-only normalization and rejects stripping tone/length or treating the engineering fixture as independent gold.
- These changes do not enable the external engine in production and do not change the IPA→Ukrainian adapter. The comparator's outputs and exact-match rates remain diagnostic only.
- Status at handoff edit time: IN_PROGRESS pending PR CI and inspection of the workflow artifact. Do not claim an external comparison was run until a successful workflow artifact is available. The expert-adjudicated gold-corpus task remains TODO.


## Handoff update — Lao external G2P smoke result (2026-10-24)

- **DONE_VERIFIED — reproducible run:** [optional comparator workflow 40092430175](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40092430175) succeeded with pinned `lao2ipa==1.0.0`; main verification suite [40092430173](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40092430173) passed. Artifact `lao-external-g2p-comparison` SHA-256: `ff669bf3c772cd250cf4524b740cbf8f52682e6ac0f3627c038a86047c7713a9`.
- 36 engineering fixtures were run, 0 runtime errors. Project IPA matched the fixture's expected IPA 36/36; external output matched it 0/36; project/external exact match 0/36. Example `ເກິ`: project `kɤ`, external `kɤ˧˥`; `ເກຽ`: project `kiːə`, external `keː˩˧iːə`. The candidate adds tone contours in many cases and has material differences in some synthetic structures. These are diagnostic only; no correctness winner can be inferred from non-gold engineering fixtures.
- The task for reproducible smoke execution is DONE_VERIFIED. The external candidate is not integrated. Empirical accuracy and source-adjudicated phonology remain blocked by the missing independent gold corpus; no percentage should be reported.


## Handoff update — Lao G2P metric-schema hardening (2026-10-24)

- The first artifact (workflow [40092430175](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40092430175)) used schema v2 and called 0/36 exact cross-engine matches an `exact_match_rate`. This was implementation agreement over engineering fixtures, not accuracy, but the field name was too ambiguous.
- New branch `fix/label-lao-g2p-diagnostic-metrics-2026-10-24` changes the report to schema v3: `implementation_agreement_rate`, `independent_gold_count: 0`, `accuracy: null`, `score_status: NOT_SCORED_NO_INDEPENDENT_GOLD`; implementation mismatches and runtime errors are separated. A unittest locks this contract.
- Pending current-head CI and optional workflow. Do not merge until green. Preserve previous artifact as historical schema-v2 evidence; new workflow artifact will establish the schema-v3 result. Gold corpus remains TODO.


### Schema-v3 follow-up fix — 2026-10-24

The first schema-v3 optional workflow [40093135298](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40093135298) produced the report but exited with `NameError: runtime_errors` because the return statement still referenced the removed local summary variable. Fixed to use `summary["runtime_errors"]` and added a regression assertion. The artifact from this failed run confirms the schema-v3 metrics themselves were emitted correctly (0 independent gold, accuracy null, implementation agreement 0.0); the workflow remains IN_PROGRESS until a fresh run and verification suite both pass.


## Final checkpoint — Lao diagnostic schema v3 verified (2026-10-24)

- Branch head tested: `8656f6a45f3d8fd16e647fc4a600645213caaaf5`; PR #14 merged as 5f003928c495e82a97f3077729ea4ec50af044ba.
- Verification suite [40093370613](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40093370613) passed. Optional comparison [40093370619](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40093370619) passed and artifact was inspected.
- Artifact SHA-256: `91e77bc29bddc76a1a598eeb3f8eeb775fb0677a3ac86a507400edb675111d02`. Schema version 3, 36 cases, 0 runtime errors, implementation agreement 0.0, independent gold count 0, accuracy null, score status NOT_SCORED_NO_INDEPENDENT_GOLD, and no `exact_match_rate` key.
- First schema-v3 attempt [40093135298](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40093135298) exposed a stale `runtime_errors` reference in the exit-status path; fixed and regression-tested. The corrected run and full verification now pass.
- Smoke task DONE_VERIFIED; linguistic accuracy remains unmeasured because engineering fixtures are not independent gold. Keep lao2ipa disabled in production.


## Final merge checkpoint — Lao metric-schema hardening (2026-10-24)

- PR [#14](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/14) merged to main at `5f003928c495e82a97f3077729ea4ec50af044ba`.
- Final branch verification [40093508377](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40093508377) and optional schema-v3 comparison [40093508384](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40093508384) passed. The artifact was inspected: schema v3, 36 cases, zero runtime errors, implementation agreement 0.0, independent gold count 0, accuracy null, and no ambiguous `exact_match_rate` key.
- Earlier exit-status bug from run 40093135298 is fixed and covered by a regression test. The run is reproducible; phonological accuracy remains unmeasured until an independent gold corpus exists.


Authoritative readiness checkpoint — 2026-10-24 12:38 UTC

This section supersedes historical workflow-status statements above where they conflict with current evidence.

- Current main HEAD: 4b2e6e881951f633a32b3d21e761666f642201b6.
- Current-main verification: DONE_VERIFIED. Run 40093704069 succeeded after schema-v3 changes. Pages deploy 40091223724 succeeded on code-equivalent site sources before optional benchmark/docs changes; no later site-source change was made.
- External G2P diagnostic: DONE_VERIFIED as execution only. Schema-v3 artifact SHA-256 91e77bc29bddc76a1a598eeb3f8eeb775fb0677a3ac86a507400edb675111d02; 36 cases, zero runtime errors, implementation agreement 0.0, independent gold count 0, accuracy null, status NOT_SCORED_NO_INDEPENDENT_GOLD.
- Remaining TODO/BLOCKED: source-adjudicated lexical IPA gold corpus; source-backed tone contours and rule environments; complete vowel/coda/context coverage; differential review of the 36 engineering fixtures. Do not infer external output is wrong merely because it differs from engineering fixtures.
- Readiness: current engineering verification is green; linguistic completeness and accuracy remain unproven. This is a research prototype, not release-ready general-purpose transcription software.


## Fail-closed handling of unconsumed Lao orthography — 2026-10-24

### Finding
The parser already emitted `UNCONSUMED_AFTER_VOWEL:<suffix>` when a source suffix was not recognized. The core pipeline downgraded confidence but still retained the IPA and Ukrainian target derived from the recognized prefix. For a malformed or unsupported whole syllable, this could expose a partial prefix transcription as though it represented the entire source unit.

### Change prepared
- When this exact parser warning is present, clear the whole-unit IPA before candidate generation, so both candidate and practical Ukrainian outputs remain empty.
- Add rule trace `PHON-IPA-WITHHELD-UNCONSUMED-ORTHOGRAPHY` and set status to `EVIDENCE LIMITED`.
- Strengthen the existing regression case for `ກາລ` to assert IPA, practical output, and candidates are withheld while the parser warning remains visible.

### Verification boundary
- PR is [#17](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/17), based on main `e209fb73579032ea07bc08ca03b96db6bffe0c40`.
- First PR-head CI run [40112919607](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40112919607) executed the full Python suite: 61 tests passed and one new regression test errored because it used non-existent model attribute names (`candidates` and `rules_applied`). The test was corrected to use the actual dataclass fields (`ukrainian_candidates` and `rules`); this was a test-harness error, not a failed linguistic assertion. Corrected-head run [40112992134](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40112992134) passed on `b785011f39e3a5b6d37901cc3ea0fabc0899fa5d`. PR #17 was then merged as `af65215f606dc69df7d4d81c20781d53398f62ae`; post-merge `main` verification [40113408058](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40113408058) passed.
- This is a fail-closed integrity fix, not a phonological expansion. Existing tone rules and IPA correspondences are unchanged; empirical accuracy remains unmeasured until an independent gold corpus is adjudicated.


## IPA benchmark harness and external engine protocol — 2026-10-24

- Added `scripts/benchmark_ipa.py`, a standard-library-only harness with strict Unicode NFC exact match, code-point Levenshtein CER (diagnostic only), and explicit missing-prediction accounting. Every independently adjudicated gold row remains in each engine's denominator; omitted outputs cannot inflate accuracy.
- Added `data/benchmark/gold.tsv` and `data/benchmark/predictions.tsv` header templates plus `tests/test_benchmark_ipa.py` covering no-gold behavior, adjudication gating, diacritic preservation, missing rows, and mismatches.
- Added `docs/benchmarking-and-external-ipa.md`; linked the existing `data/external-ipa-renderers.json` inventory to the benchmark protocol. External candidates remain optional and disabled by default.
- PR is open; current CI is queued / not yet verified. Do not merge until hosted tests pass. Local GitHub access is unavailable from the current container due network/DNS failure.
- No adjudicated gold corpus was added and no accuracy score is claimed. Candidate engine language support, actual IPA semantics, exact versions, and model/data licensing still require verification. Registry presence and smoke execution are not evidence of accuracy.
- Required next acceptance: run the repository test suite including the new harness tests; inspect all generated-artifact checks; then populate the gold set only with source-located, independently adjudicated pronunciations and rerun all engines against the same held-out set.


## External IPA/G2P and benchmark continuation — 2026-10-24

- Registry and per-language evidence notes: `data/external-ipa-renderers.json` and `docs/benchmarking-and-external-ipa.md`.
- External outputs are diagnostics only unless compared against a versioned, independently adjudicated gold set. Engineering fixtures and source-attested dictionary entries are not automatically gold.
- Shared harness: `scripts/benchmark_ipa.py`; empty templates at `data/benchmark/gold.tsv` and `data/benchmark/predictions.tsv`; tests at `tests/test_benchmark_ipa.py`.
- New research branch: `research/third-party-ipa-systems-20261024`. PR and workflow outcomes must be checked before this work is considered integrated.
- Keep IPA adaptation boundary: source spelling → structural parse → source phonology → typed IPA → Ukrainian adapter. Third-party candidates remain optional and disabled in production.
- Current true blocker: a source-located, independently adjudicated language-specific gold corpus with a documented dialect and IPA convention. Do not report accuracy until it exists.


### Verified status as of 2026-10-24

PR #20 merged as `210f673867bfe107e5d6ad8f85b284699defca9b`. Latest main verification and external comparison passed; 66 Python tests passed. `lao2ipa 1.0.0` smoke: 36 inputs, 0 runtime errors, 0/36 implementation agreement, independent gold=0, accuracy=null. Durable examples: `data/benchmark/runs/external-g2p-smoke-2026-10-24.json`; full artifact: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40119990663/artifacts/12569454564.

- Keep IPA adaptation boundary: source spelling → structural parse → source phonology → typed IPA → Ukrainian adapter. Third-party candidates remain optional and disabled in production.
- Current true blocker: a source-located, independently adjudicated language-specific gold corpus with a documented dialect and IPA convention. Do not report accuracy until it exists.


## Tone-only decomposition follow-up — merged 2026-10-24

- PR #28 merged the diagnostic classifier and tone-stripped comparison. Raw IPA and strict exact-match results remain unchanged; tone stripping is diagnostic-only and never used for production output.
- Latest successful categorized run is [40122329060](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40122329060): 36 inputs, 0 runtime errors, 0/36 strict exact matches; 29/36 tone-only string matches after diagnostic stripping (80.6%), with 7 other mismatches requiring review. Independent gold remains 0, so accuracy is null.

## IPA gold provenance gate — merged 2026-10-24

- PR #31 merged the fail-closed benchmark validation. Every row marked `ADJUDICATED` must have non-empty `gold_ipa`, `source_id`, and `profile`; otherwise scoring stops with an error rather than silently changing the denominator.
- Regression tests passed on the merged head. This validates metadata completeness, not the truth of a pronunciation label. Independent Lao gold remains absent.

## Lao tone-stripped diagnostic results — 2026-10-24

- Latest categorized artifact [workflow 40122329060](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40122329060): 36 inputs, 0 runtime errors, strict implementation agreement 0/36, tone-stripped agreement 29/36 (80.6%) diagnostic-only, 7/36 remaining non-tone/format/length mismatches, independent gold=0, accuracy=null.
- Detailed categories remain: 29 tone-suffix-only, 2 offglide convention, 4 segmental/vowel-sequence, 1 tone+length. The tone-stripped diagnostic does not change raw outputs or strict scoring; tone can be contrastive and must not be removed from production IPA.
- Durable summary: `data/benchmark/runs/external-g2p-smoke-2026-10-24.json`; artifact SHA-256 `2b7f3c5e3c02814413e42b9f2031849c21630fba9958a7e6a38de92f7a63ff55`.

## Authoritative current-head checkpoint — 2026-10-25

This checkpoint supersedes earlier notes that referred to an older main SHA or described the schema-v3 smoke as still pending.

- Current `main`: `649c4bb51b51dbc99bfe83a7fce19d0eff2b18fa`.
- Current-main verification [40124496409](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40124496409): `success`.
- Latest categorized comparator evidence [40122329060](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40122329060): 36 inputs, 0 runtime errors, strict string agreement 0/36, tone-stripped agreement 29/36 (diagnostic only), 7 remaining non-tone/format/length mismatches. Independent gold remains 0; accuracy null. Tone stripping is never a production normalization.
- Engineering smoke/CI is DONE_VERIFIED. Source-by-source tone and composite-vowel adjudication, malformed/unsupported input coverage, coda representation review, target-policy review and independent Lao IPA gold remain PARTIAL/BLOCKED. The external engine is not promoted to production and no accuracy percentage is justified.


## Conservative parser contract regression — 2026-10-25

- PR #39: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/39
- Added `tests/test_conservative_parse_contracts.py` to assert that a legal coda is accepted only at the end of the remaining syllable material and that trailing vowel structure is surfaced as unconsumed rather than silently discarded.
- Verification: `verify` workflow run [40192520398](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40192520398) completed successfully on commit `444d64d30e79dee48b7c98ed1094bb2ff4a1af97`.
- These are parser invariants, not source-adjudicated IPA gold. The independent gold count remains 0 and accuracy remains null; tone/composite-vowel adjudication remains blocked by source-located evidence and expert review.


## Parser fail-closed follow-up — 2026-10-25

- Branch: `fix/reject-lao-unconsumed-before-coda-20261025`.
- Structural defect fixed in `src/lao_ukrainian/parser.py`: the coda finder previously accepted any remaining string whose last character was a legal coda, so an input such as `ກາກງ` could be treated as if the preceding `ກ` did not exist. A coda is now accepted only when it is the sole remaining grapheme; otherwise the full remainder is marked `UNCONSUMED_AFTER_VOWEL` and downstream IPA/target output is withheld.
- Test-discovery defect found and fixed: `tests/test_conservative_parse_contracts.py` used bare pytest-style functions, while `.github/workflows/verify.yml` runs `python -m unittest discover -s tests -v`. Those three functions were therefore not collected by the configured CI command. Converted them into a `unittest.TestCase`, preserving the existing two controls and adding the malformed-prefix-before-coda regression.
- Verification: current branch run [40195428537](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40195428537) **passed**. The log confirms all three `ConservativeParseContracts` tests were executed and reports `Ran 75 tests ... OK`; browser tests, build/regeneration, reproducibility, and built-page/asset checks also passed. This is structural correctness evidence, not phonetic accuracy evidence.
- PR: [#40](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/40). Not merged in this pass.
- Still blocked for scientific completion: independent adjudicated Lao IPA gold remains 0; the existing 36-case external G2P comparison has 0/36 strict string matches and 7 non-tone/format/length mismatches after a tone-only diagnostic. Do not convert the new structural fix into a higher accuracy claim.

- End-to-end guard added in `tests/test_core.py::test_unconsumed_material_before_legal_final_withholds_full_output`: the malformed example now must have `EVIDENCE LIMITED`, no phonemic IPA, no practical Ukrainian output, no candidates, and a retained unconsumed-material warning.
- Latest exact-head verification after the end-to-end test: [run 40195680085](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40195680085) **passed**, `Ran 75 tests ... OK`, browser engine tests, build/regeneration, generated-data reproducibility, and built-page asset checks. Independent gold remains 0.


## Tone-rule provenance hardening — 2026-10-25

- Added the exact SEAsite / Northern Illinois University Vientiane tone-chart URL as `SRC-SEASITE-TONECHART` and registered a scoped claim with Ueda's peer-reviewed Vientiane phonology paper.
- Each canonical `data/lao/tone_rules.csv` row now declares `profile=Vientiane` and `evidence_id=CLM-LAO-VIENTIANE-TONE-MATRIX`. A new test resolves every row's claim and source IDs against the existing evidence registries.
- The citation supports the five-tone Vientiane-oriented class/live-dead/length/tone-mark matrix. It does **not** validate the repository's exact IPA contour symbols acoustically, nor does it justify generalizing to every Lao variety. The 2020 Nam Pua study and the W3C/R12A notes demonstrate why dialect and contour convention must remain explicit.
- Acceptance: exact branch-head CI must pass Python, browser, generated-data/reproducibility and build checks. The generator intentionally exports only runtime columns, so this evidence metadata must not change browser output.
- Still open: source passage/page-level audit for each tone rule, adjudicated acoustic contours, full cluster/coda coverage, and independent lexical gold. No accuracy claim is made.


## Pre-onset source-material guard — 2026-10-25

- Found a Python/browser contract gap: the browser already required all material before the onset to be empty or exactly one recognized preposed vowel, but Python only checked `before.endswith(pre)`. Malformed `xເເກ` could match the long-`ເ` template and silently discard the extra prefix.
- Python now applies the same allowed-prefix contract as the browser. Parser/core and browser tests assert that malformed input has no IPA or Ukrainian target output and records `UNCONSUMED_BEFORE_ONSET`.
- Exact-head `verify.yml` must pass Python tests, browser tests, generated-data reproducibility and build checks.
- This is parser integrity, not a phonological mapping. Lao cluster coverage and independent gold remain open.


- Test-first note: the first browser regression expected `null`, but the browser's existing unresolved-result contract represents missing IPA/target as an empty string. The implementation already withheld both outputs; the test now checks absence rather than requiring a specific null representation. Python still asserts `None` through its typed model.


## Lao malformed-prefix segmentation follow-up — 2026-10-25

- The first PR #43 CI run exposed a real browser defect: the per-syllable parser rejected `xເເກ`, but the word segmenter could split the malformed token and retain a plausible substring. This is an implementation bug, not merely an assertion mismatch.
- `analyzeWord` now checks material before the first Lao onset before dynamic segmentation. If it is not empty or exactly one recognized preposed vowel, the entire token is retained as one unresolved unit with no IPA or Ukrainian output.
- The browser regression asserts whole-token preservation, withheld outputs, and a diagnostic. Exact-head CI must pass before PR #43 is eligible for merge.


## Unicode control-character parity — 2026-10-25

- Found a validation gap in both runtimes: C0 controls were rejected (except line whitespace), but DEL U+007F and C1 controls U+0080–U+009F were not classified as controls consistently with Unicode control semantics.
- Python `validate_unicode` and browser `validateInput` now reject DEL/C1 controls; tests cover U+007F, U+0085 and U+009F while preserving accepted CRLF behavior.
- This is an input-integrity fix, not a phonological rule. Full branch-head CI must pass before merge.


## Post-merge reconciliation — 2026-10-25

- PR #40 strict coda guard is merged; PR #41 tone provenance is merged; PR #43 pre-onset guard and whole-token segmentation fix is merged as `0336419ad612072b61e12b9e92b6bb6b67ff9284`.
- PR #43's exact-head CI [40208462464](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40208462464) passed the complete workflow, including Python, browser, G2P harness syntax/CLI, build, generated-data reproducibility and page/asset checks.
- PR #44 added DEL/C1 control rejection in both runtimes and merged as `5353e737a8e47136fc1442a695dbd2b5724cdfc1`; exact-head CI [40208623562](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40208623562) passed.
- These are parser/input-integrity verifications. Lao IPA accuracy remains unmeasured: independent adjudicated gold count is still 0, and the external G2P diagnostic is not gold.


## Lao tone-rule matrix integrity gate — 2026-10-25

- Added a unittest contract for the existing `tone_rules.csv`: unique rule IDs, legal condition/value domains, source-claim linkage, and no ambiguous winner at the resolver's declared specificity levels across consonant class × live/dead × short/long × tone-mark combinations.
- This validates the implementation/data contract only. The rules remain scoped to a Vientiane-oriented five-tone reference matrix; no acoustic F0 contour validation or universal Lao dialect claim is made.
- Exact-head CI must pass the full Python/browser/build/reproducibility/page workflow before merge.


- Post-merge evidence: PR #46 is merged as `4a01b1bf37ee0fae6579430a3ada33680e4debb9`; exact-head workflow [40209554020](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40209554020) passed. LAO-TONE-001 remains IN_PROGRESS because matrix integrity does not adjudicate acoustic contours or all dialect-specific examples.


## IA spelling and length correction — 2026-10-25

- A direct source review of Richard Ishida's *Lao Orthography Notes* (updated 28-Apr-2026, “Diphthongs, triphthongs, and rhymes”) identified an error in the existing vowel registry and engineering fixture: `ເ◌ັຽ` was labelled short IA, `ເ◌ັຍ` was also labelled short, and unsupported preposed `ເ◌ຽ` was labelled long IA.
- Corrected the Python parser, browser engine, canonical vowel registry, structural-vowel table, evidence claims, generated browser data, and shared positive/negative fixtures. Long IA is now `ເ◌ັຽ` or `ເ◌ຍ`; short IA is `ເ◌ັຍ`; standalone/medial `◌ຽ` remains separately supported where structurally applicable. The unestablished preposed `ເ◌ຽ` sequence must withhold IPA and Ukrainian output.
- Source: https://r12a.github.io/scripts/laoo/lo.html, updated 28-Apr-2026, lines 593–607. This is a correction to an orthographic pattern claim and test fixture, not an independent lexical gold label.
- Implementation branch `fix/lao-ia-vowel-length-evidence-20261025` was merged through PR #48 as `585891afdf85e00ff4ec5a7c95e13b6eb4570634` (squash). Exact-head verification on branch commit `8f19d6fd26cb707f1dd292f1ac3ec57cca47bef9` passed in workflow [40214418105](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40214418105): all Python tests, optional harness syntax/CLI checks, browser engine tests, build, generated-data drift, and built-page/relative-asset checks. The optional external G2P diagnostic also passed on the same code state in [40214418066](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40214418066); it remains a comparison, not an accuracy score.
- Regression evidence retained: the initial run [40214219757](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40214219757) exposed that an empty-prefix template could match a postposed `◌ຽ` despite a preposed `ເ`. Both vowel matching and suffix consumption now require the exact preposed context, and the negative test checks that `ເ◌ຽ` remains unconsumed with no IPA/Ukrainian output. The later exact-head suite passed.
- Local `git clone`/test execution was unavailable because the environment could not resolve `github.com`; remote CI supplied the test evidence. Accuracy remains unmeasured (independent gold count 0).


- Follow-up adversarial review caught a browser-only segmentation hazard: after correctly rejecting `ເ◌ຽ` as a vowel pattern, dynamic word segmentation could still salvage `ເ+onset` as /eː/ and leave `ຽ` as an unresolved suffix. The whole-token guard and browser regression were merged in PR #43 as `0336419ad612072b61e12b9e92b6bb6b67ff9284`; exact-head workflow [40208462464](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40208462464) passed Python, browser, harness syntax/CLI, build, generated-data reproducibility and built-page/asset checks. This item is verified; do not retain the old instruction that CI is pending.


## Multiple Lao tone-mark fail-closed guard — 2026-10-25

- Found a parser integrity gap in both Python and browser engines: a syllable containing more than one tone mark selected the first mark, stripped all marks before structural parsing, and could still emit IPA/Ukrainian output as if the orthography were valid.
- Python now emits `MULTIPLE_TONE_MARKS`; the core withholds IPA, tone, candidates, and practical Ukrainian output and records `PHON-IPA-WITHHELD-MULTIPLE-TONE-MARKS`. Browser analysis rejects a token with multiple tone marks and prevents dynamic segmentation from rescuing adjacent duplicate marks.
- Added Python and browser regression tests for `ກ່້າ`. This is an input-integrity correction, not a phonological expansion or accuracy claim.
- Acceptance: exact-head `verify.yml` must pass Python unittest discovery, browser tests, generated-data drift, build, and built-page/asset checks. Independent adjudicated Lao IPA gold remains 0; accuracy remains unmeasured.


## Post-merge current-head checkpoint — 2026-10-25

- Multiple-tone-mark fail-closed fix merged as `316dab931ca4cc842b4e3dcb5869546761b50b9d` via [PR #51](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/51).
- Exact PR-head verification [40216312547](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40216312547) passed; post-merge `main` verification [40216376688](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40216376688) and Pages deployment [40216376751](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40216376751) also passed.
- Python/browser regressions require multiple tone marks to withhold IPA, tone, candidates and practical Ukrainian output. This remains input-integrity evidence, not linguistic accuracy evidence. Independent adjudicated gold remains 0; tone/cluster/lexical source adjudication remains open.


## Structural uncertainty and tone-contour contract — 2026-10-25

- PR [#53](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/53) merged as `58385a0f36953c970d936123cb67192600510067`.
- Python and browser now withhold IPA, Ukrainian output, tone and contour for short-vowel structures that require a coda when no coda was parsed. A partially parsed prefix no longer carries a tone inferred from an incomplete syllable.
- Python's `SyllableAnalysis.tone_contour` now exposes the matched rule's registered contour, consistent with browser `toneContour`. Shared fixture `tests/fixtures/tone_contour_cases.json` checks two existing Vientiane-scoped tone rules and two unresolved short-vowel cases across runtimes.
- Exact-head CI [40221383984](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40221383984) passed. Post-merge main verification [40221658071](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40221658071) and Pages deployment [40221658065](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40221658065) passed.
- The shared fixture is an implementation contract, not independent phonetic gold. Exact acoustic contours, the dialect scope of tone rules, full initial clusters, and an independently adjudicated lexical corpus remain open.


## Romanization → IPA → Ukrainian result order — 2026-10-29

- Open draft PR [#55](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/55) adds a distinct Lao-Latin romanization panel ahead of IPA and Ukrainian practical transcription, with independent copy actions.
- Profile: ordered literal-rule subset from Unicode CLDR `common/transforms/Lao-Latin.xml`, transform variant UNGEGN, marked provisional by upstream. This is not a full ICU transform interpreter. Upstream explicitly notes final-consonant handling remains incomplete. Unmapped Lao code points are preserved and make the output partial.
- Exact-head CI for `63802e6b81300998f7b04ec57e540a248fb36c37`: [verification run 40780941839](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40780941839) **passed**. Python tests, browser engine tests, generated data reproducibility and built-page asset checks passed; the new romanization unit tests also passed.
- Status: UI/engine integration **PARTIAL / CI-PASS**. Romanization must not be confused with IPA or with the existing Ukrainian candidate pipeline; tone metadata in IPA remains independent.
- Next acceptance gates: implement/verify the full ICU context rules or explicitly constrain coverage further; add sourced word/sentence fixtures including coda-sensitive cases; manual browser/mobile and copy-action QA; independent review of the provisional UNGEGN scope. Keep PR draft until reviewed.


## Publication checkpoint — 2026-10-29

This checkpoint supersedes earlier notes in this handoff saying the romanization PR was open/draft.

- PR #55 was merged to main as fdd8e788344cbfd57cddf71034117b4ac0dae9b5.
- Exact post-merge verification [40782820596](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40782820596) passed.
- Exact post-merge GitHub Pages deployment [40782820604](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/40782820604) passed and reported URL: https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/
- Published output order: Lao romanization → IPA → Ukrainian practical transcription. The current CLDR/UNGEGN implementation remains a constrained provisional subset; see the limitations above.
- Remaining acceptance gates include coda-sensitive sourced fixtures, full transform-context handling or stricter coverage bounds, and manual browser/mobile/copy QA. Publication does not mean linguistic completeness.


## Shared Ukrainian target adaptation checkpoint — 2026-10-30

- Draft PR #56, branch `fix/shared-ukrainian-phonetics-2026-10-30`, applies the shared target policy after Lao phonology and IPA.
- Aspirated /kʰ tʰ pʰ/ now produce к' т' п' in practical output. IPA continues to carry aspiration. /ʔ/ remains distinct and does not trigger the apostrophe.
- /h/ → г, /ɡ/ → ґ, genuine /x/ → х. Affricates include /tɕ/ and /t͡ɕ/ → ч, /dʑ/ and /d͡ʑ/ → дж, /t͡s/ → ц, /d͡z/ → дз, /t͡ʃ/ → ч, /d͡ʒ/ → дж; /ʃ ʒ/ → ш ж. Supported palatalization is represented explicitly.
- Updated Python and browser regressions and compound examples for the resulting aspiration marker. Regenerated `web/data.js` from canonical CSV; independently reconstructed generator output matched the committed artifact byte-for-byte.
- Exact-head verification [41075912762](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41075912762) passed the complete `verify` workflow. Verified branch head: `ed252abd34cb6b20c908234e75873e0b02a89762`.
- PR #56 remains draft and unmerged. Previously merged PR #55 and the published romanization layer were preserved.

The mapping changes are project-level Ukrainian practical decisions, not an official standard and not independent Lao pronunciation gold. The research gold corpus remains empty and measured accuracy remains unreported. Existing segmentation, cluster, tone-scope and lexical adjudication blockers are unchanged.


## Continuation — GitHub Pages release path · 2026-10-30

- Deployment target confirmed by the owner: **GitHub Pages only**; Vercel is not part of this release path.
- Existing `.github/workflows/pages.yml` deploys only from `main` and uses the official Pages artifact/deploy actions. Its asset assertion expected the unversioned CSS URL and would reject the new cache-busted stylesheet URL. Updated the assertion to accept the versioned relative asset path and extended the artifact gate to check the editorial specimen, copy-feedback live region, skip links and methodology navigation.
- Pages workflow correction commit: `a175669427ba6ffbe6c11a05fca3817d3531027a`. Verify workflow run [41111527416](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41111527416) was queued when this handoff entry was written; do not treat it as passed until completed.
- The Pages workflow cannot publish from the feature branch by its normal push trigger. Publication requires the reviewed PR to land on `main`; then the existing push trigger builds and deploys the static `dist/` artifact. No Vercel configuration or project was created or changed.
- `LAO-UI-001` remains `IN_PROGRESS` until actual browser QA is completed at 1440px, 768px and 390px, including keyboard operation. CI assertions are not a visual review.
- `LAO-DEPLOY-001` remains `TODO` until the post-merge Pages workflow succeeds and both public URLs serve the new build.
- Latest branch head at this checkpoint: `a175669427ba6ffbe6c11a05fca3817d3531027a`; branch `design/lao-layout-20261030`; PR #61 remains open. No release tag created.


## Post-merge checkpoint — 2026-10-30

- PR #61 was squash-merged into `main`: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/61
- Main merge commit: `10faed6e0012935f4001932aada1f9ed68a65eb2` (source branch `design/lao-layout-20261030`, head `8aff9cca546c2cd86e24d7dc1c5231eefab4eb44`).
- The GitHub Pages workflow is configured to run on pushes to `main` when the site or Pages workflow files change. This merge includes `index.html`, `system.html`, `web/**` and `.github/workflows/pages.yml`, so it matches the deploy trigger. The workflow uses only GitHub Pages; no Vercel target is configured.
- The latest exact-head `verify` run [41111609245](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41111609245) remained queued when checked. Do not report it as passed. An earlier UI implementation commit passed verify run [41110855525](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41110855525).
- Deployment and visual acceptance are not yet marked complete: the available GitHub connector did not expose the push-triggered Pages run status, the public Pages URL could not be fetched in this session, and browser screenshot review was unavailable because the browser service had exhausted its credits. `LAO-DEPLOY-001` remains `TODO`; `LAO-UI-001` remains `IN_PROGRESS` until visual QA at 1440px, 768px and 390px plus keyboard interaction review.
- No linguistic engine, source registry, phonetic mappings, or research accuracy claims were changed by this design/deployment batch. Research corpus and phonological adjudication blockers remain as previously documented.


## Pages deployment gate update — 2026-10-30

- Post-merge Pages workflow: [41111967539](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41111967539), commit `10faed6e0012935f4001932aada1f9ed68a65eb2`.
- At the time of the initial check, the deploy job was `waiting` at the `github-pages` environment. This wait later resolved automatically; no owner approval or environment-setting change was required. See the final deployment confirmation below.


## Final Pages deployment confirmation — 2026-10-30

- GitHub Pages run [41111967539](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41111967539) for main commit `10faed6e0012935f4001932aada1f9ed68a65eb2` completed with conclusion `success`.
- Both jobs succeeded: `build` (including browser regression tests, `npm run build`, artifact checks and Pages artifact upload) and `deploy` (`actions/deploy-pages@v4`). The environment wait resolved without an approval action from this session.
- `LAO-DEPLOY-001` is now **DONE_VERIFIED** at the workflow/deployment level. Public URL HTTP smoke-check could not be performed: web fetch rejected the Pages host and container DNS/network access was unavailable. URLs remain the configured Pages target: https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/ and https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/system.html.
- `LAO-UI-001` remains **IN_PROGRESS** pending actual visual browser QA at 1440px, 768px and 390px and keyboard-only review. Do not equate passing CI assertions with visual QA.
- The deployment completion was documented in the subsequent main-branch handoff commit; no product code change was needed after the successful Pages deployment.


## Continuation — selectable romanization-to-Ukrainian mode · 2026-10-30

- Baseline: `main` at `d64e201f6d417c71e3437daccfa465ddb77e224f`; dedicated branch: `feat/romanization-ukrainian-mode-20261030`. No open PRs existed at branch start. Previously merged PR #55 (provisional CLDR romanization panel) and PR #64 (vertical full-width service layout) were preserved.
- User selected a **two-mode selector** in the Ukrainian result card. Phonetic mode remains the default. The optional romanization mode consumes the output of the existing CLDR subset and never changes the IPA-first phonetic path.
- Added `web/romanization-ukrainian.js`, selector markup and state in `index.html`/`web/app.js`, responsive selector styles, regression tests, and methodology/requirements/decision/limitations/README/final-audit updates.
- The new adapter maps CLDR romanized spelling through a project-defined orthographic table, retains punctuation/whitespace/digits, preserves unsupported characters and reports `PARTIAL`. It does not restore tone, vowel length or pronunciation absent from the romanization.
- TDD evidence: test-only commit `ee43e4fd0a0a7a5e484edb39f0a47f42cb8e9194` failed in verify run [41118552977](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41118552977) at browser tests with `ERR_MODULE_NOT_FOUND` for the not-yet-implemented adapter; all 46 existing engine tests passed. This was the expected RED result.
- Current branch head at handoff update: `efd3de18296b2b09440f8ca0e554ae567ddf6e21`; exact-head verify run [41119097168](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41119097168) was in progress when this entry was written. Do not mark LAO-ROM-UA-001 complete until this and a final post-documentation verification pass.
- Local clone and local command execution were unavailable because container DNS could not resolve `github.com`; GitHub Actions is the execution environment for the repository-defined suite. Manual browser screenshots/keyboard QA were not available here; LAO-UI-001 remains IN_PROGRESS.
- No PR was opened or merged yet. The independent Lao IPA gold corpus remains empty; no empirical phonetic accuracy claim is added.


## Final engineering verification — selectable romanization mode · 2026-10-30

- `LAO-ROM-UA-001`: **DONE_VERIFIED** for the implementation contract at commit `cfa95799c47eb683e590b061e4f40b6b4f154737`. Exact-head GitHub Actions verify run [41119525542](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41119525542) succeeded: 92 Python tests, 46 browser engine tests, 7 romanization tests, 5 web-layout tests, optional external-G2P harness syntax/CLI, browser data generation, no generated-data drift, and built-page/relative-asset checks.
- TDD history: test-only commit `ee43e4fd0a0a7a5e484edb39f0a47f42cb8e9194` failed as expected because the new adapter module was absent. The first implementation run then caught a provenance-label assertion mismatch; the label was corrected and the exact-head suite passed. Both failed runs were reviewed, not hidden.
- Branch remains based directly on `main` at `d64e201f6d417c71e3437daccfa465ddb77e224f`; all changes are confined to the dedicated feature branch. No existing PR or unrelated branch was reused or modified.
- The existing CLDR romanizer remains provisional and incomplete. The new Ukrainian adapter is a deterministic orthographic project policy, not phonetic transcription. It cannot restore tone, length, or pronunciation distinctions absent from the romanized string.
- Local clone/test execution remains blocked by container DNS failure for `github.com`; the complete repository verification ran on GitHub Actions. Manual screenshot/keyboard review at 1440px, 768px and 390px remains unavailable; `LAO-UI-001` stays IN_PROGRESS. GitHub Pages deploy remains a post-merge action; this branch was not published or merged.
- Independent adjudicated Lao IPA gold remains 0. The feature does not improve or validate phonological accuracy.


## User correction and syllable-engine implementation — 2026-10-30

- Historical interpretation of the user's clarification at that checkpoint: the romanization method must translate **syllables**, not substitute Latin letters one by one. The then-applied blanket h → г rule inside kh/th/ph was subsequently corrected by source review and is superseded by D-008; standalone Lao /h/ still maps to г.
- Replaced the character-level adapter with `web/romanization-syllable-engine.js`. The parser models onset, vowel nucleus and coda, recognizes the CLDR preposed-vowel order, applies documented position-sensitive final forms, and assembles Ukrainian syllables. The later source-grapheme crosswalk correction is recorded below and is the current policy.
- The primary Ukrainian card still has the two-method selector. The romanization method now has its own visible syllable trace (romanized syllable, onset, nucleus, coda, Ukrainian result and status); the IPA/phonetic trace remains separately labelled.
- Ambiguous concatenated romanization is not guessed. For example, the engine withholds an ambiguous continuous parse and marks it partial; unsupported fragments remain visible in brackets.
- Added evidence sources/claims for the provisional CLDR Lao-Latin transform and the EKI/UNGEGN BGN/PCGN 1966 report. The report explicitly says Lao has no UN-approved romanization system and no national romanization system; CLDR marks its transform provisional and leaves special final-consonant handling as TODO.
- Exact-head workflow [41123400527](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41123400527), commit `9a4841c53705fa245f23f5c060e53cb146d8a185`: Python 92, browser engine 46, romanization 9, syllable-engine 9, web-layout 5; external-G2P harness syntax/CLI, browser build, generated-data reproducibility and built-page/relative-asset checks all passed.
- The subsequent commits update validation/audit/handoff documentation only. Final documentation-head verification is still required. PR #65 remains open and unmerged; no deployment was performed. Manual visual/keyboard QA remains open; independent Lao IPA gold count remains 0.


## Final verification checkpoint — 2026-10-30

- Exact implementation/evidence commit `02dd2bfe24e09a10fdb08265a4074aedbce97c8c` passed workflow [41123807011](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41123807011). Repository audit passed with 43 consonant rows, 34 vowel rows, 17 tone rules, 69 Ukrainian mappings, 19 evidence sources and 33 claims; all claim-to-source references resolved. Python 92, browser engine 46, romanization 9, syllable engine 9, web layout 5, external-G2P harness syntax/CLI, build, generated-data reproducibility and built-page/asset checks passed.
- A pre-existing CSV defect was discovered by the new audit: one evidence claim contained unquoted commas, shifting CSV columns. The claim text was quoted correctly; the audit then passed. The verify workflow now runs `python scripts/audit.py` before the test suite.
- Branch remains based on `main` at `d64e201f6d417c71e3437daccfa465ddb77e224f`, with no commits behind main. PR #65 is open, mergeable, and intentionally unmerged. No deployment was performed.
- The current method is syllable-based, not letter-by-letter. BGN aspirate digraphs kh/th/ph map to к'/т'/п'; independent Lao /h/ maps to г. The primary IPA-first method is unchanged. This supersedes the blanket h rule recorded in earlier historical checkpoints.
- Remaining non-code acceptance: manual visual and keyboard QA at 1440px, 768px and 390px; expert review of project-specific romanization-to-Ukrainian syllable correspondences; full CLDR/ICU transform coverage and lexical segmentation. No independent IPA gold corpus exists (count 0), so empirical pronunciation accuracy remains unmeasured.


## Final syllable-parser verification checkpoint — 2026-10-30

- Exact implementation commit `753b82c89076b2e23fbbcd937df45bf4289b7dfc` passed [workflow 41124439725](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41124439725): repository data/evidence audit (43 consonants, 34 vowels, 17 tone rules, 69 UA mappings, 19 evidence sources, 33 claims with all references resolved); Python 92; browser engine 46; romanization transform/compatibility 10; syllable engine 12; web layout 5; external-G2P harness syntax/CLI; build; generated-data reproducibility; built-page/relative-asset checks.
- The syllable parser now resolves CLDR preposed-marker/postposed-nucleus sequences, uses longest-match onset/coda tokens, and detects competing segmentations. The joined example `ékhôaniav` is deliberately partial because the boundary between `ékhôa` and `niav` is ambiguous; explicit `ékhôa-niav` parses deterministically.
- The next commits update documentation and PR metadata only; exact final documentation-head verification remains pending. PR #65 remains open, mergeable, unmerged and undeployed.


## Source-grapheme / romanization / Ukrainian crosswalk correction — 2026-10-30

- User requested an explicit check between Lao letters, their Latin romanization and Ukrainian output so aspirated forms are not confused with an actual /h/ sound.
- Primary evidence reviewed: Richard Ishida, *Lao Orthography Notes*, consonant inventory and “Consonant sounds to characters” (the reference separates aspirated /kʰ tʰ pʰ/ from /h/ and maps them to ຂ/ຄ, ຖ/ທ, ຜ/ພ versus ຫ/ຮ); the same reference describes the limited onset-cluster model. The EKI/UNGEGN BGN/PCGN 1966 report provides the Latin spellings kh, th, ph, h, x.
- Corrected policy: kh → к', th → т', ph → п' for the source consonant letters ຂ/ຄ, ຖ/ທ, ຜ/ພ; standalone h → г only when sourced from ຫ/ຮ. BGN x from ຊ is /s/ and maps to с, not кс. Final h is not a valid Lao coda and is withheld. The adapter checks romanization against the original Lao onset and marks mismatches or non-1:1 alignment PARTIAL.
- The current crosswalk validates source onset and supported coda graphemes against CLDR romanized forms; the visible trace displays both source positions and their verification status. Existing phonetic IPA-first engine and its output path remain unchanged. This is a source-aware orthographic crosswalk, not a claim that the romanization preserves tone or all phonetic information.
- TDD red evidence: test-only commit a9c71713d5caa31a2f19273df172eb782a8ff622 triggered [workflow 41131862367](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41131862367); audit and Python tests passed, and the browser tests failed as intended on the new crosswalk expectations.
- Intermediate implementation run [41133435559](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41133435559) passed audit, Python tests and external-G2P harness but failed one pre-existing provenance-label assertion because the updated source string omitted the word “romanization”. Corrected in commit fc5d5eba43b890aa3bc4126f4c3af11ae59c6e69; this is a test-contract wording repair, not a change to the phonological mapping. Latest exact-head CI is still required.


## Source-vowel and high-class nasal romanization crosswalk — 2026-10-31

- The official UK government copy of the BGN/PCGN 1966 Agreement was checked alongside the EKI/UNGEGN report. Note 5 explicitly states that silent ຫ is generally omitted before sonorants and that ໜ/ໝ are abbreviated forms of ຫນ/ຫມ. These ligatures are therefore romanized n/m, not h+n/h+m; the adapter now maps them to Ukrainian н/м when source syllable structure confirms the correspondence.
- The source-aware crosswalk now checks three positions: onset grapheme ↔ romanized onset, source vowel-structure ID ↔ romanized nucleus, and supported coda grapheme ↔ romanized coda. The app extracts vowel identity from the IPA-first parser's `VOWEL:<ID>` rule trace; it does not use the IPA output to generate this romanization result.
- Source vowel evidence resolves homographic romanizations. `ກາມ` parses as A + final ມ, while `ກຳ` parses as the AM nucleus; both may yield `kam`, but source-aware output can select the correct syllable structure. Without source evidence, the engine withholds ambiguous `kam`.
- Source syllable evidence similarly resolves `niav` as ໜ + IA_LONG + final ວ. Without the source, `niav` has competing parses and remains PARTIAL. The full `ເຂົ້າໜຽວ` source can now be segmented from source evidence rather than relying on an invented hyphen.
- New evidence records: `CLM-LAO-ROM-HIGH-NASAL-LIGATURES`, `CLM-LAO-ROM-VOWEL-CROSSWALK`, and `CLM-LAO-ROM-KAM-DISAMBIGUATION`; new source `SRC-PCGN-LAO-1966`.
- Code/test changes are on the existing PR #65 branch. Exact-head CI now passes at 7fef1a326c8d1f7c5dfc0cb3c2cb41a4ee9b4140 (workflow 41137160734); LAO-ROM-UA-001 is DONE_VERIFIED for the implemented subset. Manual visual/keyboard QA, expert linguistic review of uncovered cases and gold-corpus evaluation remain outstanding.


## Exact-head verification update — 2026-10-31

- Task ledger: `LAO-ROM-UA-001` = **DONE_VERIFIED** for the implemented source-aware romanization subset. Verified implementation head `d0b9a585a3edf2ad0c89ba9f9b10fcbc35aa62e6` passed workflow [41137893545](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41137893545).
- Audit: 43 consonant rows, 34 vowel rows, 17 tone rules, 69 Ukrainian mappings, 20 evidence sources, 44 evidence claims; all evidence references resolved.
- Tests: Python 92; browser engine 46; romanization integration 19; syllable crosswalk 27; web layout 5. External-G2P harness syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks all passed.
- New official source: UK government copy of the BGN/PCGN 1966 agreement. Note 5 supports silent ຫ omission before sonorants and abbreviated ໜ/ໝ forms; the implementation covers the supported written digraphs and ligatures, while the BGN /r/ case remains unsupported by the structural parser. The engine now checks written onset form, source vowel ID and supported coda; it applies the silent-hoa rule to the implemented expanded forms, and does not generate this route from IPA. BGN's /r/ case remains unsupported by the source parser.
- Remaining separate work: manual screenshots at 1440/768/390px, keyboard-only review, live Pages verification, expert review of uncovered romanization/vowel patterns, full CLDR/ICU coverage and independent gold corpus. No merge or deployment was performed.

## Ukrainian target sequence extension — 2026-10-31

- User requirement reaffirmed that Ukrainian consonant distinctions must be preserved, not approximated by a generic Cyrillic substitution.
- Research check: the 2025 Encyclopedia of Modern Ukraine entry “Щ” describes the letter as the combination of [ш] and [ч]; the Journal of the International Phonetic Association's Ukrainian description identifies it as [ʃ] plus an affricate [t͡ʃ]. These sources are now registered as SRC-ESU-SHCH and SRC-JIPA-UKRAINIAN, linked through CLM-UA-SHCH-SEQUENCE.
- Added exact sequence mapping /ʃt͡ʃ/ → щ to the canonical IPA correspondence CSV. The adapter's existing longest-match algorithm chooses this longer sequence before /ʃ/ and /t͡ʃ/; isolated /ʃ/ remains ш and isolated /t͡ʃ/ remains ч. This is an orthographic target mapping, not a claim that the sequence is one affricate or a Lao phoneme.
- Test-first evidence: test-only commit 1411af39ef9c5fdaa805ef1ff5689d75c5bc0ca9 failed as expected (ʃt͡ʃa produced шча instead of щ) in workflow [41140800731](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41140800731). The expanded Python/browser target test commit d796200c77c1fb24a7022fad3bd21a29e431d720 likewise exposed the missing target sequence before implementation in [41140863656](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41140863656).
- Implementation and generated browser data updated in 3d0d71cc505695eb9e7e0dc5b60f40227cc79565. Exact-head workflow [41140937597](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41140937597) passed: audit 43 consonants, 34 vowels, 17 tone rules, 70 Ukrainian mappings, 22 sources, 45 claims; Python 94; browser engine 47; romanization integration 19; syllable crosswalk 27; web layout 5; external-G2P harness syntax/CLI; production build; generated-data reproducibility; built-page and relative-asset checks.
- Updated PR #65 description to remove the obsolete blanket h → г statement and document the actual source-aware aspiration and Ukrainian target rules. PR remains open and unmerged; no deployment was triggered from the feature branch.
- Remaining blockers: independent expert review of the full target mapping inventory; representative adjudicated Lao IPA gold corpus (currently 0); visual/keyboard QA at 1440px, 768px and 390px; full CLDR/ICU romanization coverage; cluster and lexical segmentation coverage. These are not satisfied by deterministic CI.

- Final target inventory review also made the /h/ versus /ɦ/ relationship explicit in the README and Ukrainian target specification: both map to г in this target policy, but they remain distinct source values; /ɡ/ maps to ґ and /x/ to х. This documentation-only clarification is verified by the subsequent exact-head workflow and is included in the final branch tip.


## Repository reconciliation and exact-head verification — 2026-10-31 (continued)

- Re-read the current default branch and PR inventory. `main` is `d64e201f6d417c71e3437daccfa465ddb77e224f`; the active feature branch `feat/romanization-ukrainian-mode-20261030` is based on that commit and compares 263 commits ahead, 0 behind. This is inherited branch history, not 263 commits created in this continuation.
- PRs #61, #62, #63 and #64 are closed as merged. Their merge commits are respectively `10faed6e0012935f4001932aada1f9ed68a65eb2`, `2e6fa9b18f0ab7b9057e1ccb84577c6c29ed1941`, `1f7ae5291db88c1150137d75225bcdf88dea5b0e` and `d64e201f6d417c71e3437daccfa465ddb77e224f`. Their responsive/interface work is therefore already in the current base; no cherry-pick or duplicate implementation was made.
- PR #56 is also closed as merged at `f59caa5b3a965fb18f14bdf23b4e0c72ec156152`. The formerly open branch `fix/shared-ukrainian-phonetics-2026-10-30` was compared with current `main`: its canonical correspondence CSV and Ukrainian target specification are byte-identical to main, and its target fixtures/tests contain no additional unmerged change. The branch is historical/diverged; no port is needed. The old PR #56 draft/unmerged wording in earlier chronological notes is superseded by this reconciliation.
- PR #65 remains open, base `main`, head `bd2b0b05e00c884d20818dce914603b4a0b09cc3`. No merge, branch deletion or force-push was performed.
- Exact-head workflow [41141316134](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41141316134) completed successfully for `bd2b0b05e00c884d20818dce914603b4a0b09cc3`. Verified steps: repository data/evidence audit; Python 94; browser engine 47; romanization integration 19; syllable crosswalk 27; web layout 5; external-G2P harness syntax/CLI; canonical browser-data build/regeneration; generated-data reproducibility; built-page and relative-asset checks. This is engineering verification, not linguistic adjudication.
- Deployment evidence: Pages workflow [41117044318](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41117044318) successfully built and deployed the exact current `main` commit `d64e201f6d417c71e3437daccfa465ddb77e224f`; both `build` and `deploy` jobs completed successfully. This supersedes the earlier 10faed6 deployment checkpoint. Direct visual/HTTP smoke verification remains separate from workflow deployment success.
- Remaining gates are unchanged: independent expert review of Ukrainian target mappings; licensed, versioned and expert-adjudicated Lao IPA gold corpus; source-by-source vowel/tone/coda/cluster adjudication; full CLDR/ICU romanization coverage (including unsupported `ຫຣ`); and visual/keyboard QA at 1440px, 768px and 390px. Do not infer linguistic readiness from green CI.


## Post-merge completion checkpoint — 2026-10-31

- PR #65 (`feat: add syllable-based romanization-to-Ukrainian mode`) was squash-merged to `main` as `b2e1187629829b4242aa2430a9901d264910eea1`. It preserves the IPA-first default and adds the bounded, source-aware CLDR/BGN romanization syllable adapter, source registries, Ukrainian `/ʃt͡ʃ/ → щ` longest-match mapping, UI selector, and regression coverage.
- Main verification for the merge commit passed in [run 41142746494](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41142746494): Python 94; browser engine 47; romanization integration 19; syllable crosswalk 27; web layout 5; data/evidence audit; external-G2P harness syntax/CLI; build; generated-data reproducibility; built-page/relative-asset checks.
- The first Pages deployment attempt [41142746466](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41142746466) failed only because `pages.yml` still required the exact unversioned app script URL. PR #66 fixed the stale assertion; it was squash-merged as `a001046462de564dd2cb89e9237caa221624163c`.
- Exact-main verification [41142874231](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41142874231) and Pages deployment [41142874311](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41142874311) both passed on `a001046462de564dd2cb89e9237caa221624163c`. Pages build, artifact assertions, upload and deploy all succeeded.
- `LAO-DEPLOY-001` is now `DONE_VERIFIED` at the workflow/deployment level. `LAO-UI-001` remains `IN_PROGRESS` because real-browser visual screenshots and keyboard-only QA were not available. `LAO-CORPUS-001` is `BLOCKED` pending a licensed independently adjudicated gold corpus and qualified Lao linguistic review. `LAO-UKR-001` remains `PARTIAL` pending independent expert review of the complete target inventory. Release remains deferred.
- PR #56 and PRs #61–#64 were already merged in the base and were reused, not reimplemented. PR #65 and the focused Pages workflow fix PR #66 are now merged. No user branches were deleted or force-pushed.


## Public research-status reconciliation — 2026-10-31

- Reconciled the service homepage and methodology status with the actual merged main state: the IPA-first method remains default; the optional source-aware romanization syllable adapter is available for a bounded subset; the exact Ukrainian target sequence `/ʃt͡ʃ/ → щ` is explicit; and the silent-`ຫ`/`ໜ`/`ໝ` support is described as a subset rather than full phonological/tone coverage.
- Corrected stale wording that implied all `ໜ/ໝ` forms were unimplemented. The remaining gap is complete phonological and tonal adjudication, not the already implemented romanization crosswalk subset.
- Added a public-status regression test. Test-first failure on the old copy: [41183451808](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183451808), browser suite 5 passed / 1 failed at the intended stale-status assertion. Corrected exact-head verification: [41183689662](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183689662), audit passed (43 consonants, 34 vowels, 17 tone rules, 70 UA mappings, 22 sources, 45 claims); Python 94; browser engine 47; romanization integration 19; syllable crosswalk 27; web layout 6; optional external-G2P harness syntax/CLI; production build; generated-data reproducibility; built-page and relative-asset checks all passed.
- Task `LAO-STATUS-PUBLIC-001`: `DONE_VERIFIED` for the public status copy and automated regression only. `LAO-DOCS-001` remains `PARTIAL`; `LAO-UI-001` remains `IN_PROGRESS`; independent gold corpus remains 0 and accuracy null. Real-browser visual/keyboard QA, expert linguistic review and corpus work remain blocked by external/manual evidence, not by this documentation change.
- PR #68 merged as `6293f52848b675ff53c2a1d191cdcbca3cb034b4`. Exact-main verification [41183960495](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183960495) and Pages deployment [41183960573](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183960573) both passed on that commit. No application phonology, romanization behavior, canonical data, or generated artifacts were changed.

## Post-merge exact-main verification and deployment — 2026-10-31

- PR #68 merged as `6293f52848b675ff53c2a1d191cdcbca3cb034b4`; the homepage, methodology, master handoff, validation and final audit now describe the deployed state.
- Exact-main verification [41183960495](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183960495) passed: audit (43 consonant rows, 34 vowel rows, 17 tone rules, 70 Ukrainian mappings, 22 sources, 45 claims); Python 94; browser engine 47; romanization integration 19; syllable crosswalk 27; web layout/status 6; external-G2P harness syntax/CLI; build; generated-data reproducibility; built-page and relative-asset checks.
- GitHub Pages workflow [41183960573](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183960573) passed both build and deploy jobs. This is deployment evidence, not visual or linguistic validation.
- `LAO-DEPLOY-001` remains `DONE_VERIFIED`; `LAO-UI-001` remains `IN_PROGRESS` pending real-browser screenshots and keyboard-only QA. Gold corpus remains 0; accuracy remains null. No external G2P comparison was rerun.

## Post-merge evidence reconciliation — PR #69 — 2026-10-31

- PR #69 merged as `8664d800c683af28b2af840027844d53471d25d3`. README now links to stable workflow histories rather than calling a fixed run the latest deployment.
- PR #69 exact-head verification [41183931581](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183931581) passed; its changes were documentation and public wording only.
- Exact-main verification [41183960495](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183960495) passed: audit (43 consonants, 34 vowels, 17 tone rules, 70 Ukrainian mappings, 22 sources, 45 claims); Python 94; browser engine 47; romanization integration 19; syllable crosswalk 27; web layout/status 6; optional external-G2P harness syntax/CLI; build; generated-data reproducibility; built-page and relative-asset checks.
- Pages deployment [41183960573](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41183960573) passed both build and deploy jobs on the merged commit.
- No application behavior or linguistic evidence changed. Visual QA and keyboard-only review remain uncompleted; gold corpus remains 0 and accuracy remains null.

## Tone-mark domain correction — 2026-10-31

- Primary source: Appen Butler Hill, *Language Specific Peculiarities Document for Lao as Spoken in Laos* (LDC2017S08), p. 14. It states that Lao tone marks are used with open syllables; `໊` (`mai ti`) and `໋` (`mai catawa`) are rare in modern writing, are used with middle-class consonants, and indicate high-falling and low-rising tones respectively. SEAsite's Vientiane chart places its common `mai ek` and `mai tho` columns under live/smooth syllables.
- Root cause: every marked row in the previous `tone_rules.csv` used `syllable_type=*`. Both engines therefore returned tones for dead syllables, including short-vowel checked syllables and long-vowel stop-final syllables.
- PR #73 changes all eight marked rows to `live`, renames their IDs to expose that selector condition, adds a source-linked rare-mark claim, updates the generated browser mirror, and adds repository-audit checks. Unmarked dead-syllable rules are unchanged.
- The shared `tone_contour_cases.json` now includes 24 dead-syllable cases (3 onset classes × 4 marks × 2 dead-rime shapes); Python core and browser engine consume the same fixture. Additional Python selector tests assert the full matrix and rare-mark restrictions.
- Test-first RED: [41189555009](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41189555009) failed exactly on the new regression (16 failing subcases), confirming the old wildcard behavior. Post-fix exact-head verification is pending. Do not mark this task DONE_VERIFIED until the full workflow passes.

## Tone-mark and rhyme-class correction — 2026-10-31

- Test-first RED run [41189555009](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41189555009) reproduced 16 failures: wildcard tone-mark selectors assigned tones to dead syllables. The source basis is Appen Butler Hill, *Language Specific Peculiarities Document for Lao as Spoken in Laos* (2017), p. 14, plus the SEAsite Vientiane chart.
- A first correction then exposed a separate classification issue: the engine treated every short-labelled nucleus without a coda as dead. This misclassified open diphthongs and the AM rhyme. Ueda (1994, pp. 96–97) describes VV rhymes (long vowels or diphthongs) as permitting an absent final consonant, while short monophthongal rhymes generally require one. The classifier now reads canonical `nucleus_type` and `coda_class` separately from phonetic vowel length.
- The canonical `vowels.csv` now distinguishes monophthong/diphthong nucleus type; Python and browser classifiers preserve the original IPA and use that structural metadata for live/dead assignment. The generated browser registry includes the metadata, and the generator reproduces it.
- Shared `tone_contour_cases.json` now has 37 cases: 24 marked dead-syllable cases across three onset classes × four marks × two dead-rime types, plus open short-diphthong and nasal-final cases. Both engines consume the same fixture.
- The final exact-head workflow [41190189983](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190189983) passed: audit (43 consonants, 34 vowels, 17 tone rules, 70 UA mappings, 23 sources, 47 claims); Python 97; browser 47; romanization integration 19; syllable crosswalk 27; web layout 6; optional external-G2P harness syntax/CLI; production build; generated-data reproducibility; built-page/relative-asset checks. Total: **196 tests passed**.
- Intermediate failures were retained as evidence: [41189875486](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41189875486) exposed the open-AI classifier issue; [41190146649](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190146649) exposed an incorrect fixture expectation (the onset in `ໄກ` is middle-class `ກ`, not high-class). Both were corrected before the final passing run.
- This closes the selector/rhyme implementation contract only. It does not resolve all dialect-specific tone analyses, establish acoustic contours, create an independent gold corpus, or certify pronunciation accuracy.

### Final branch-head verification — 2026-10-31

The final branch head `803d1346b6278c3b25260063931bf72dc4e10457`, including the updated master handoff, final audit and validation records, passed exact-head workflow [41190275031](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190275031). All steps passed: repository audit; Python 97; browser 47; romanization integration 19; syllable crosswalk 27; web layout 6; optional external-G2P harness syntax/CLI; production build; generated-data reproducibility; built-page and relative-asset checks. Total: **196 tests passed**. PR #73 was subsequently merged as `0b99fd451507717664a0190dbc3bcfb7069ce15c`; post-merge main/Pages verification remains unconfirmed and is tracked in `LAO-POSTMERGE-VERIFY-001`.

## PR #73 merge and post-merge evidence — 2026-10-31

- PR #73 merged by squash as `0b99fd451507717664a0190dbc3bcfb7069ce15c`. The merged code is the same tree that passed final PR-head workflow [41190329422](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190329422), including 196 deterministic tests and build/data reproducibility.
- The merge changes `data/lao/vowels.csv`, `data/lao/tone_rules.csv`, `src/lao_ukrainian/phonology.py`, `web/engine.js`, `web/data.js`, the generator, evidence registries, shared fixtures and documentation. Therefore a new Pages deployment is expected from the main-branch push.
- Post-merge main verify and Pages deployment are **not confirmed** in this run. The GitHub connector's `fetch_commit_workflow_runs` currently returns only pull-request-triggered runs; `get_commit_combined_status` returned no classic status entries for the merge commit. The Firecrawl fetch attempt failed with an insufficient-credits response, and the public Pages URL was inaccessible through the web fetcher. These are evidence-access blockers, not evidence that the workflows failed or succeeded.
- `tests/test_core.py` had two unused imports left from a discarded duplicate fixture-test attempt; PR #74 removes them. This is a hygiene-only correction.
- Acceptance criteria for `LAO-POSTMERGE-VERIFY-001`: retrieve the exact-main verify run for `0b99fd451507717664a0190dbc3bcfb7069ce15c`; retrieve the Pages build and deploy runs triggered by PR #73; verify the public `index.html` and `system.html` reflect the generated build. Until then, keep the deployment evidence blocked/unconfirmed.

### PR #74 exact-head verification — 2026-10-31

PR #74 exact-head workflow [41190577692](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190577692) passed on `56436f6f980bf7eceb148b9d7d32f935f6325d3f`: audit (43 consonants, 34 vowels, 17 tone rules, 70 UA mappings, 23 sources, 47 claims); Python 97; browser 47; romanization 19; syllable crosswalk 27; web layout 6; optional external-G2P harness syntax/CLI; build; generated-data reproducibility; built-page/relative-asset checks. Total: **196 tests passed**. The PR only removes unused imports and updates handoff/audit records. Post-merge push and Pages runs remain unconfirmed for the evidence-access reasons above.

## PR #74 merge — 2026-10-31

- PR #74 merged by squash as `2c53e174b2bc36f56b15efe84c350a5941ff0a82`. It removes only unused imports and updates the handoff/audit/validation records; no application or deployment files changed.
- Exact PR-head verification [41190649502](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41190649502) passed all 196 tests, repository audit, build, generated-data reproducibility and built-page checks.
- The current `main` head is now `2c53e174b2bc36f56b15efe84c350a5941ff0a82`. Its post-merge push verification remains unconfirmed through the available connector. Pages was not retriggered by PR #74 because it changed no paths listed in `pages.yml`; the expected deployment after PR #73 is still unverified.

## Lao tone-mark storage-order validation — 2026-10-31

- Source: Richard Ishida, *Lao Orthography Notes*, tone and code-point sequence sections. The reference says tone marks are stored after the base consonant or superscript vowel sign; tone marks on written onset sequences attach to the second character; the mark precedes the spacing AM letter.
- Added `CLM-LAO-TONE-MARK-ORDER` to the evidence registry. Python parser and browser engine now validate mark placement before stripping tone marks. A malformed mark before a combining vowel sign, after AM, after a coda, or before the onset causes IPA, tone, and Ukrainian output to be withheld.
- Shared `tests/fixtures/tone_mark_order_cases.json` contains five valid and four invalid controls, consumed by Python and browser tests. Valid cases include `ກ່າ`, `ກິ່`, `ກ່ຳ`, `ຂວັ່ນ`, and `ຫຍ້າ`.
- Test-first RED: [41208426712](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41208426712) ran 99 Python tests; all five valid cases passed and all four invalid-order cases failed before implementation.
- First post-implementation run [41208655729](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41208655729) passed the new mark-order tests but failed 12 existing dead-short tone fixture assertions because those synthetic cases placed tone marks before `ັ`. Corrected the 12 fixture spellings to store the mark after `ັ` (e.g. `ຂ່ັບ` → `ຂັ່ບ`), preserving the intended dead-syllable selector coverage while satisfying the source-backed storage rule.
- Exact-head verification [41208764334](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41208764334) passed on `5fb2d98ac6e263fa591846eaa32e16f0bacea8bd`: audit (43 consonant rows, 34 vowel rows, 17 tone rules, 70 Ukrainian mappings, 23 sources, 48 claims); Python 99; browser 48; romanization 19; syllable crosswalk 27; web layout 6; optional external-G2P harness syntax/CLI; production build; generated-data reproducibility; and built-page/relative-asset checks. Total: **199 deterministic engineering tests passed**. The external G2P comparison itself was not run. `LAO-TONE-MARK-ORDER-001` is therefore `DONE_VERIFIED`; independent pronunciation accuracy remains outside this evidence.

## Lao labialized onset and boundary model — 2026-10-31

- Source-backed claim `CLM-LAO-LABIALIZED-ONSETS` records the restricted modern Lao onset inventory and the prohibition before rounded vowels. The canonical `data/lao/onset_clusters.csv` contains 11 grapheme forms for eight phonological values: `tʷʰ`, `tɕʷ`, `kʷ`, `kʷʰ`, `ʔʷ`, `sʷ`, `ŋʷ`, `lʷ`.
- Python and browser engines use the same generated registry and preserve the superscript `ʷ` in IPA. No Ukrainian mapping is guessed; cluster outputs remain IPA-only / `EVIDENCE LIMITED` until the target mapping is adjudicated.
- `Cວ` followed by unrounded vowel signs is parsed as a labialized onset where the base-onset vowel parse is incomplete. Rounded-vowel cluster candidates are rejected. If both `C + UO-long-open` and `Cວ + AA` consume `Cວາ`, the parser withholds IPA, tone and target output as ambiguous. This avoids silently selecting either interpretation.
- Preposed vowels are analyzed before the complete onset. Silent high-class `ຫ` digraphs are now found after a preposed vowel, including the `ເຫຼ...` pattern.
- Test-first RED: PR #77 initial run [41209268262](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41209268262) failed the new cluster tests before the registry/parser implementation existed. A follow-up exposed a dropped multiple-tone-mark diagnostic; that diagnostic was restored before the passing run.
- Exact-head verification [41210220456](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41210220456) passed on `8b1ae956d08c4acf1b1e1febae970c0b88ebd0ec`: audit (43 consonants, 11 onset clusters, 34 vowels, 17 tone rules, 70 UA mappings, 23 sources, 49 claims); Python 105; browser 49; romanization 19; syllable crosswalk 27; web layout 6; production build; generated-data reproducibility; built-page/relative-asset checks. Total: **206 deterministic engineering tests passed**.
- Optional external diagnostic [41210220450](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41210220450), artifact `13045313856` (SHA-256 `5836186658043fcb1986f3c00f22b6941be12d2841f8b8b06e5d58c10aae6e92`), used `lao2ipa` 1.0.0 (Apache-2.0) on 37 vowel-precedence engineering controls: 0 strict raw matches, 31 tone-stripped agreements (diagnostic only), six non-tone differences (four segmental/vowel-sequence and two AI offglide-convention). The report states `independent_gold_count=0`, `accuracy=null`; it is not an accuracy measure or gold source. It did not compare the new onset-cluster fixture.
- `LAO-CLUSTER-001` is `DONE_VERIFIED`. `LAO-UKR-001` remains `PARTIAL` because no Ukrainian correspondence is registered for the labialized IPA inventory. `LAO-G2P-DIFF-001` remains `PARTIAL` until the six comparator differences are checked against primary linguistic sources; the external implementation is not an adjudicator.


## Romanization standard and matrix checkpoint — 2026-10-31

- Added [romanization-to-ukrainian-matrix.md](romanization-to-ukrainian-matrix.md) to make the current method explicit and reviewable.
- Selected the BGN/PCGN 1966 convention as represented by CLDR Lao-Latin for the separate orthographic route. PCGN's Laos Factfile states that Laos has no official current romanization and that PCGN continues to use its 1966 agreement. The project label remains provisional, not official.
- Preserved the existing syllable-level adapter, source vowel-ID checks, onset/coda checks and ambiguity withholding. The existing detailed source → CLDR → Ukrainian table in methodology.md remains canonical; the new document points to it rather than duplicating implementation data.
- The user-approved product contract is two separate methods: orthographic romanization-based Ukrainian rendering and IPA-first phonetic Ukrainian rendering. Romanization cannot be used to invent IPA/tone/length; phonetic output may remain PARTIAL/UNSUPPORTED.
- Current task statuses: LAO-ROM-STD-001 DONE_VERIFIED (source review); LAO-ROM-MATRIX-001 PARTIAL; LAO-ROM-COVERAGE-001 PARTIAL; LAO-ROM-REVIEW-001 BLOCKED pending specialist review of ambiguous nuclei, loanwords and conventional names.
- Branch: work/romanization-matrix-completion-20261031. No runtime code changed in this checkpoint; no new test result is claimed.


## Final romanization checkpoint — 2026-10-31

- Final audit register updated with PR #79 merge SHA b99733814f4b322df230ac66dade236593e24035.
- Main verification [41228957865](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41228957865) passed after the documentation merge.
- Pages is live at https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/; last verified deployment run [41228752306](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41228752306) deployed commit 550d1d63b31965e68b40f30cd5099601ab203ec8. PR #79 was docs-only and did not require a new runtime deployment.
- The existing syllable-level romanization adapter and tests were preserved. No runtime code or phonetic behavior was changed in this continuation.
- Remaining: exhaustive source-unit coverage and independent Lao specialist review of ambiguous nuclei, loanwords and conventional names.


## Sentence-level source-preservation regression — 2026-10-31

- Added and merged PR [#81](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/81) as `542d66268e96b98a309ff45bca167d4b1e4d4541`.
- The regression runs the supplied Lao greeting sentence through the browser engine and asserts that all non-whitespace source units, including punctuation, remain represented in the segmentation; it also requires a non-empty result.
- Exact-head workflow [41238184863](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41238184863) passed repository data/evidence audit, Python tests, external-G2P CLI syntax check, browser engine tests, build, generated-data reproducibility, and built-page/relative-asset assertions.
- This is a source-preservation and segmentation regression, not independently adjudicated IPA or Ukrainian gold. It does not establish pronunciation accuracy for the whole sentence.
- No runtime code or Pages build input changed in PR #81; the last verified Pages deployment remains run [41228752306](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41228752306) for commit `550d1d63b31965e68b40f30cd5099601ab203ec8`.

## Full-sentence romanization crosswalk regression — 2026-10-31

- Main head: \`9e439f4a56c6c5f91635195c5413acd964480b6c\` (PR #84).
- PR #84 adds the supplied full Lao greeting sentence to the existing CLDR Lao-Latin → source-aware Ukrainian syllable crosswalk tests. The test derives source syllable evidence from the Lao structural analyzer, runs the complete sentence through \`romanizeLao\`, then adapts the romanized result using the aligned source groups. It verifies non-empty outputs and preservation of explicit spaces and punctuation.
- Exact-head workflow [41240383835](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41240383835) passed all configured gates: repository data/evidence audit, Python tests, external-G2P harness syntax/CLI, browser engine tests, production build, generated-data reproducibility, and built-page/relative-asset checks.
- This is a sentence-level engineering regression, not independently adjudicated IPA or Ukrainian lexical gold. The test allows \`PARTIAL\` because the crosswalk deliberately withholds unsupported/ambiguous cases; it does not claim a fully correct sentence transcription.
- No runtime code or Pages build input changed in PR #84. The last recorded Pages deployment remains run [41228752306](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41228752306) for commit \`550d1d63b31965e68b40f30cd5099601ab203ec8\`; no newer deployment is claimed.
- Existing blockers remain: exhaustive source-unit coverage, specialist review of ambiguous nuclei/loanwords/conventional names, IPA-to-Ukrainian correspondence for labialized \`ʷ\`, and independent pronunciation gold. The system remains a partial research prototype.

## Short mixed-text romanization regression — 2026-10-31

- PR #87 merged as \`a4871384fb195c732bd8acf4ed941875cb7263e8\`.
- The supplied short sample \`ສະບາຍດີ 123! ພາສາລາວ.\` now has an explicit romanization input-integrity regression. It verifies Latin output and preservation of ASCII digits, spaces, exclamation mark and full stop.
- Exact-head workflow [41242351010](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41242351010) passed repository data/evidence audit, Python tests, external-G2P harness checks, browser engine tests, build, generated-data reproducibility, and built-page/relative-asset checks.
- This is not a gold transcription or sentence-accuracy score. It does not change runtime code or trigger the path-filtered Pages workflow. Existing linguistic evidence blockers remain unchanged.


## Native numerals and mixed Latin sentence regression — 2026-10-31

- PR #89 merged as `3a38d1f5500f12b13f2d0f5c0ab89a4470a2cc40`. The sample `ຂາ ໒໐໒໖, ABC-42!` verifies that Lao numerals remain visible, ASCII digits and Latin text are preserved, and spaces/comma/exclamation mark survive CLDR romanization. The result remains `PARTIAL` because the Lao numerals are deliberately retained as source numerals rather than assigned an unverified transformation.
- Exact-head workflow [41242834364](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41242834364) passed repository data/evidence audit, Python tests, external-G2P harness validation, browser engine tests, canonical data generation/reproducibility, and built-page/relative-asset checks.
- Combined with PR #87's short mixed-text sentence and PR #84's full greeting sentence, romanization now has explicit coverage for sentence spaces, punctuation, ASCII digits, Lao numerals, Latin mixed text and unsupported-code-point preservation. These are engineering regressions, not independently adjudicated lexical gold or accuracy scores.


## Main-head verification after mixed-text regressions — 2026-10-31

- Current `main` head: `2ae2971c2526cba57504e294f37caf64c964c3f6` (documentation synchronization after the native-numeral/mixed-text regression chain).
- Exact-main verification [41243897060](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41243897060) completed successfully. The job passed the repository data/evidence audit, Python tests, optional external-G2P harness syntax/CLI validation, browser engine tests, canonical browser-data build/regeneration, generated-data reproducibility, and built-page/relative-asset assertions.
- Main explicitly covers the full Lao greeting sentence in source-preservation and syllable-level CLDR → Ukrainian paths; short mixed Latin/ASCII-number text; and native Lao numerals alongside Latin text, ASCII digits, spaces and punctuation. Unsupported numerals remain visible and are not assigned an unverified conversion.
- This is engineering coverage for source preservation, segmentation and route integration. It is not an independently adjudicated IPA/Ukrainian gold corpus and does not establish full-sentence phonetic accuracy.
- The last verified Pages deployment remains [41228752306](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41228752306), for commit `550d1d63b31965e68b40f30cd5099601ab203ec8`. Latest changes are tests/documentation and do not alter the deployed runtime artifact; no newer Pages deployment is claimed.
- Remaining blockers: exhaustive source-unit coverage, specialist adjudication of ambiguous nuclei/loanwords/conventional names, Ukrainian adaptation for labialized `ʷ` segments, and independently reviewed pronunciation gold. Research prototype status remains unchanged.


## Post-merge verification for PR #90 — 2026-10-31

- PR #90 merged as `69fa43e7d66e2c4c6468945497ff5a1b1ab7b717`; it synchronizes the main-head verification, sentence-level regression summary and romanization matrix without changing runtime code.
- Exact post-merge main workflow [41246317109](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41246317109) passed on the merge commit. The prior main implementation head `2ae2971c2526cba57504e294f37caf64c964c3f6` had already passed [41243897060](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41243897060).
- Last verified Pages deployment remains [41228752306](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41228752306) for `550d1d63b31965e68b40f30cd5099601ab203ec8`; PR #90 and the intervening updates are documentation-only and do not change the published runtime artifact.
- This closes the exact-main engineering verification checkpoint, not the linguistic research gates. Independent IPA/Ukrainian gold remains absent; exhaustive source-unit coverage and specialist review remain open.


## Whole-message mixed-script regression — 2026-11-01

- PR [#92](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/92) merged as `9c5e8b3b6cbbfbea6d7914141cf34abca7107cdc`.
- Added a full-message CLDR romanization case containing Lao, a real tab, ASCII identifier/digits, CRLF, Lao native numerals, punctuation, Khmer-script passthrough and emoji.
- Exact expected output preserves all non-Lao text and separators. Native Lao numerals remain visible and the result is correctly marked PARTIAL rather than silently claiming full coverage.
- Exact PR-head verification [41289891336](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41289891336) passed: repository audit, Python suite, optional G2P harness syntax/CLI validation, browser suite, canonical data regeneration/reproducibility and built-page/relative-asset checks.
- This is an orthographic source-preservation regression, not IPA gold or pronunciation accuracy evidence.


## Goruut comparator research — 2026-11-01

- Task `LAO-G2P-GORUUT-001`: `PARTIAL` (upstream availability/source triage only; runtime execution and quality validation pending).
- Inspected and pinned upstream Goruut commit `b224bde02151f8f86d0fe260804e4ca743bda620`; upstream README advertises Lao, IPA output, word tokens, tone support, but no syllable tokens or tie bars and no number/date normalization. The source-code repository contains an MIT license; embedded language asset licenses remain unaudited.
- Added the source-backed candidate record to `docs/benchmarking-and-external-ipa.md` in PR [#93](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/93). Exact PR-head CI [41302057418](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41302057418) passed.
- No runtime invocation or output artifact was produced. Gold count remains 0; no accuracy or winner claim. Next acceptance: run pinned Go comparator in isolated optional workflow, audit dictionary/model provenance, and compare only on independent expert-adjudicated Lao IPA.


## Goruut asset licensing reconciliation — 2026-11-01

- Task `LAO-G2P-GORUUT-001` remains `BLOCKED` for runtime execution, not merely PARTIAL: the source-code MIT license does not establish rights for the language-specific lexicon/model assets.
- The pinned Goruut source tree contains embedded files under `dicts/lao/`; Goruut's own data-preparation documentation states these model assets derive from a `lexicon.tsv`. The corresponding separate `neurlang/dataset/lao/` lexicon is present, but dataset repo metadata declares no license, root tree has no LICENSE/COPYING, and the README does not allocate a license/provenance to this language.
- No runtime invocation, output artifact, or quality claim is made. Next acceptance: per-language source/provenance and rights for both lexicon and derived weights, then owner-approved usage decision, followed by isolated pinned execution and independent expert IPA adjudication.
- Detailed evidence and exact upstream paths: `docs/audits/current/GORUUT-ASSET-LICENSE-REVIEW-2026-11-01.md`.


## External corpus/source triage — 2026-11-01

- Task `LAO-MEKONGPHON-001`: `PARTIAL` for discovery and evidence triage; external data import / benchmark gold remains `BLOCKED` pending source-specific rights and expert validation.
- MekongPhon LREC 2026 source triage is PARTIAL: the paper reports 367k Lao orthography–IPA pairs; inspected GitHub main `f80f6c1840c4818b51e05f2e00cded4701a5b662` includes lexicon/train/eval files, a 500-sentence qualitative sample and reproducible pipeline. Import remains BLOCKED because the repository has no declared license; source lexicon derives from SEAlang and sentence IPA is generated by greedy lexicon lookup over OPUS text with OOV sentences filtered. The split script reserves only 100 lexicon lines (seed 1234), not an independent expert gold corpus. Inspect paper adjudication protocol and secure component-level rights before import. Gold remains 0.
- No external corpus rows, IPA labels, model weights or audio were copied into the repository. No accuracy score or engine ranking is claimed.
- Full source register and acceptance gates: `docs/audits/current/EXTERNAL-PHONETIC-CORPUS-TRIAGE-2026-11-01.md`.


## LAO-GORUUT-RUNTIME-001 — PARTIAL

- Added an optional, test-only HTTP runtime probe for Goruut at pinned upstream commit `b224bde02151f8f86d0fe260804e4ca743bda620`. It explicitly enables `Lao` in Goruut's `BuiltinDictLanguages`, builds the upstream Go binary, starts the documented HTTP service and records every raw JSON response for source-engineering probes (including multiword/punctuation cases). `scripts/benchmark_goruut.py` records engine commit, language identifier, input SHA-256, raw response, token outputs and errors. It performs no IPA normalization and always reports `accuracy: null`, independent gold=0. Workflow: `.github/workflows/optional-goruut-runtime.yml`; artifact retention 30 days. Project fixtures are engineering probes, not adjudicated gold.
- Acceptance: exact-head optional workflow must pass; inspect raw output for language coverage, unknown-word behavior, punctuation, multiword segmentation, malformed/unicode cases and phonetic output consistency. Keep raw data and errors; do not normalize tone/length/diacritics.
- Status remains PARTIAL until runtime artifacts are inspected and language-specific expert gold exists. The test-only CI checkout is not a production dependency or data import.


## LAO-GORUUT-RUNTIME-001 — PARTIAL (runtime executed; not promoted)

- The pinned Goruut runtime was executed, not merely inspected. Go 1.23.12, Lao explicitly enabled; 23 engineering probes yielded 18 usable outputs/5 empty; 100 MekongPhon eval rows yielded 81 usable outputs/19 empty. Strict NFC+outer-whitespace source-attested concordance was 8/100 (8%); heuristic diagnostic: 13 tone-only, 1 tone/length, 59 segmental/format, 19 no output. This is NOT accuracy or gold: MekongPhon sentence IPA is lexicon-generated and its eval is not independent expert adjudication. Server log repeatedly reports missing `weights9.bin.zlib`. Do not promote. Full evidence: `docs/audits/current/GORUUT-RUNTIME-EVALUATION-2026-11-01.md`.
- Runtime/build/HTTP availability is verified for the returned probes. Phonetic accuracy, dialect coverage and IPA convention are not verified; independent expert gold remains 0.
- Acceptance to progress: investigate the repeated missing `weights9.bin.zlib` warning and raw outputs; resolve unsupported/empty responses; create a language-specific expert-adjudicated held-out IPA set; rerun and inspect exact artifacts. Production integration remains deferred until those gates pass.


## LAO-GORUUT-RUNTIME-001 — PARTIAL, repeatability evaluated

- Three-repeat re-evaluation supersedes one-shot counts: engineering probes 18/23 usable, with 7/18 usable outputs unstable across repetitions; MekongPhon 81/100 usable, with 13/81 unstable; only 4/100 source-attested rows matched exactly across all three repetitions (10/100 matched at least once). Example `ຄົນ` alternated between `kʰon˩˨` and `kʰon˧˥`. This demonstrates a serious tone/reproducibility defect. It remains source-attested concordance, not accuracy. See runtime evaluation audit.
- Production integration remains blocked by insufficient source concordance, missing/unsupported outputs or incomplete phonetic forms. Independent expert gold remains 0.
- Next acceptance: investigate upstream missing-weight warning and language-specific mapping; resolve every no-output and unstable-tone case; commission expert IPA gold; rerun the pinned artifact and retain raw evidence.


## Cross-engine comparator evidence — PARTIAL

- Additional optional lao2ipa 1.0.0 run on the 37-case engineering fixture: 0/37 exact string agreements, 31 tone-suffix-only, 2 diphthong-offglide, 4 segmental/vowel-sequence differences; zero runtime errors. The local engine matched its own fixture 37/37, but that fixture is not gold. This points to a major tone-convention difference and six cases requiring segmental review, not a winner. Latest Goruut three-repeat: 18/23 engineering outputs, 12 stable/6 unstable; 81/100 MekongPhon outputs, 70 stable/11 unstable; 5/100 all-repeat source-attested exact/notation matches, 10/100 at least one repeat. Accuracy remains null.
- No external result is accepted as independent gold. Production selection remains blocked pending expert adjudication and repeatable, dialect-scoped validation.


**Goruut warning caveat:** the pinned language module contains `weights8.bin.zlib`, but the server log attempts `weights9.bin.zlib`; no `weights9` asset exists in the inspected pinned tree. The loader path and causal relation to phonetic failures are unproven. Track this as an unresolved upstream runtime warning, not a confirmed root cause.


## LAO-GORUUT-RUNTIME-001 — PARTIAL (exact-head evidence recorded)

- Exact PR #96 head `bca9d4a802be0e873bef34618da78bd73cd6eb79` runtime build and HTTP probe passed: [41310804516](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41310804516); artifact SHA-256 `025e5444d0a096ca07c39cbf9297ef4229275937ff487d38548fd3a551269612`.
- Three-repeat results: engineering 18/23 usable (8 stable, 10 unstable); MekongPhon eval 81/100 usable (68 stable, 13 unstable); 19/100 eval inputs returned no output; strict all-repeat source-attested concordance 2/100, at least-one-repeat 9/100. Not accuracy; gold=0.
- Missing `weights9.bin.zlib` warning persists; causal relation unknown. Keep as optional research comparator only; production promotion rejected.
- Full run evidence and config/input hashes: `docs/audits/current/GORUUT-RUNTIME-EVALUATION-2026-11-01.md`.


## Goruut nondeterminism root-cause finding — Lao

- Across the latest artifact, all 10/10 unstable engineering inputs and all 13/13 unstable MekongPhon-eval inputs carried Goruut's RandomizationWordsCount / RandomizationWordsChoices metadata. Metadata appeared on 11/23 engineering inputs and 17/100 eval inputs; not every ambiguous input changed across the three samples. The response metadata is therefore a direct upstream signal for the observed instability, not an inference from output differences alone.
- Upstream pinned selector counts homographs and falls back to a random dictionary pronunciation when no preferred entry is selected; response counters are `RandomizationWordsCount` and `RandomizationWordsChoices`. See [selector source](https://github.com/neurlang/goruut/blob/b224bde02151f8f86d0fe260804e4ca743bda620/repo/services/parts_of_speech_selector_service.go#L168-L205).
- Missing `weights9.bin.zlib` is a separate warning; causality is not established.


## LAO Goruut source-coverage gate — PARTIAL

- Raw runtime evidence was re-analysed using `PrePunct`, `CleanWord`, and `PostPunct`; non-empty phonetic output is not sufficient evidence of complete coverage.
- - MekongPhon eval: of 100 inputs, 81 had a phonetic response and 19 had none. Only **47/100** had complete source coverage; **34/100** had partial source coverage; 19/100 had no output. The 13 unstable cases were among the 47 complete-coverage outputs and all 13 carried Goruut's randomization counters. The 34 partial cases were stable but had dropped/relegated source characters.
- - Engineering probes: 18 responses, 5 no-output; 13 complete coverage and 5 partial coverage. Ten complete-coverage cases were unstable; all ten carried randomization counters.
- - This re-analysis shows that response count alone overstated usable coverage. The benchmark harness is being extended to report source coverage separately from response availability and IPA concordance.
- The benchmark harness now has tests for dropped source characters and source letters in punctuation fields; exact-head CI is still pending. No accuracy score or production promotion is claimed.
- Full evidence: `docs/audits/current/GORUUT-RUNTIME-EVALUATION-2026-11-01.md`.


## Owner scope decision — temporary test-only use — 2026-11-01

The repository owner explicitly directed that external Goruut assets may be used for temporary verification and comparison without blocking these tests on license review. Accordingly:

- **Test-only execution:** authorized for this research task; do not stop runtime probes because the external asset license is unresolved.
- **No data/model import:** no Goruut dictionary, model weight, or MekongPhon source row is copied into the product runtime or committed as a corpus by this decision.
- **Production packaging or redistribution:** not authorized by this instruction and remains outside this test-only scope; asset provenance/rights must be revisited before any bundling, redistribution, or production deployment.

This is a project scope decision, not a legal conclusion about the upstream assets.


### Lao source-coverage repeat-run evidence

## Independent repeated CI run — source-coverage and randomization variability

A second three-repeat run on the same pinned engine, same 100-row MekongPhon input SHA `5351af5ed545f68886a99f0e8d88c91fdbdf46c4df885d40e166b8a3b32cd241`, and same config SHA `afdab11396e77d171fd4683c8692dbe8513edfe6ed02aa3a20bac9db9f11c44c` produced a different phonetic result profile:

- Run [41312511636](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41312511636), artifact [13085893546](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41312511636/artifacts/13085893546), ZIP SHA-256 `76fba836abbafcc6ffe9c153da46e895f9b97a2dd8677b070a59c1b5857225d7`.
- 81/100 responses; 19 no output. Source coverage: 47 complete, 34 partial, 19 unknown/no output (same coverage split as prior run).
- Reproducibility changed: 66 stable, 15 unstable (prior run: 68 stable, 13 unstable). 17/100 inputs carried dictionary-randomization metadata across 51 repeat responses; all 15 unstable cases were flagged.
- Strict all-repeat source-attested concordance changed from 2/100 in the prior artifact to **3/100**; at-least-one-repeat matches changed from 9/100 to **10/100**. Neither is accuracy; this run-to-run movement is itself evidence that the random homograph fallback makes the comparator unsuitable for stable scoring.
- Engineering probes: 13/23 complete coverage, 5/23 partial coverage, 5/23 no output; 7/18 returned outputs were unstable and all 7 had randomization metadata.

The new report contract therefore correctly separates response availability, source coverage, randomization ambiguity, repeat stability and source concordance. No score is promoted to accuracy.



## Final Goruut PR #96 reconciliation — 2026-11-01

- Final branch head: `168bb118d69c3ddc4c9c406f517cd2a93857dda0`. Repository verification [41313419948](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41313419948) and pinned runtime [41313419967](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41313419967) both **PASS** on this exact head. The repository job covered data/evidence audit, Python/browser tests, build/regeneration and generated-data drift; the runtime job built the pinned Go engine and captured three repeats.
- Artifact [13085974013](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41313419967/artifacts/13085974013), SHA-256 `c0e61794e98941be9a2e6449fc5f2052f9f5ead20abf366ea09d98881b45c850` (downloaded archive independently hashed and matched).
- Final 100-row MekongPhon result: 81 outputs, 19 none; coverage 47 complete / 34 partial / 19 unknown; 68 stable / 13 unstable; 17 inputs with randomization metadata; strict all-repeat source-attested matches 3/100 and any-repeat matches 9/100. The 23 engineering probes: 18 outputs, 5 none; 13 complete / 5 partial; 12 stable / 6 unstable. Accuracy remains null; independent gold=0.
- This exact-head run supersedes earlier 9/10 any-repeat concordance and repeatability counts where they differ. The server's missing `weights9.bin.zlib` warning remains unresolved and is not established as the cause of phonetic failures.
- Status: runtime-probe implementation and exact-head engineering verification **DONE_VERIFIED**; external-engine phonetic validity and production promotion remain **BLOCKED/PARTIAL** pending expert-adjudicated Lao IPA gold, dialect/profile specification and upstream issue investigation. Goruut remains test-only.


## Latest Lao evidence correction — final PR #96 head

The fresh exact-head runtime [41324653309](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41324653309), artifact [13091041338](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41324653309/artifacts/13091041338), SHA-256 `9ecae015a35a20c61733211cafbcf7143ab2a7b96a4160cba7f6a06eae56af63`, supersedes the earlier 9/100 any-repeat and 6/18 unstable figures in the preceding addendum: final 100-row MekongPhon diagnostic is 81 outputs, 19 none; 47 complete / 34 partial / 19 unknown; 68 stable / 13 unstable; 17 randomized inputs; strict all-repeat matches 3/100, any-repeat matches 10/100. The 23 engineering probes are 18 outputs, 5 none; 13 complete / 5 partial / 5 unknown; 11 stable / 7 unstable; 11 randomized inputs. These remain source-attested diagnostics, not accuracy.

The separate lao2ipa comparison [41324653409](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41324653409), artifact [13090422512](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41324653409/artifacts/13090422512), reports 0/37 exact implementation matches: 31 tone-suffix-only, 2 diphthong-offglide and 4 segmental/vowel-sequence differences. This is an engineering-fixture comparison, not gold or accuracy. Both artifact ZIP hashes were independently recomputed and matched GitHub digests. No production engine is selected.


## Final Lao run reconciliation — PR #96

The latest final-head run [41325409867](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41325409867), artifact [13090188882](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41325409867/artifacts/13090188882), SHA-256 `e566c5bdb4d7b55c544a47b57ab64634a69ea48bc9ac31c68d8c5cbad5945f76`, supersedes preceding counts: 100-row MekongPhon 81 outputs / 19 none, 47 complete / 34 partial / 19 unknown, 66 stable / 15 unstable, 17 randomized inputs, 4 strict all-repeat matches / 10 any-repeat matches. Engineering probes: 18 outputs / 5 none, 13 complete / 5 partial / 5 unknown, 10 stable / 8 unstable, 11 randomized inputs. Exact-head verification [41325409941](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41325409941) and external comparator [41325409853](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41325409853) passed. lao2ipa: 0/37 exact, with 31 tone-only, 2 offglide and 4 segmental/vowel-sequence differences. Accuracy remains null; independent gold=0. Downloaded artifact hashes matched GitHub digests.


## Session closeout — 2026-11-01

- PR [#96](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/96) was reviewed and squash-merged into `main` as `4bb002a16787053d337bc89279f02afab4c0e4f5`. The main branch head was verified to equal that SHA.
- Post-merge repository verification [41326226223](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41326226223) PASS; post-merge external G2P diagnostic [41326226230](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41326226230) PASS.
- Final PR-head runtime [41325800728](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41325800728) PASS; artifact [13091306560](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41325800728/artifacts/13091306560), SHA-256 `f7df1f158b51eb08ee8498a334a56a04cb885b7751870d7a824983da84679b65`. The 100-row result: 81 outputs, 19 none; 47 complete, 34 partial, 19 unknown; 68 stable, 13 unstable; 17 randomized inputs; 3 strict all-repeat and 9 any-repeat source-attested matches. The 23 engineering probes: 18 outputs, 5 none; 13 complete, 5 partial, 5 unknown; 9 unstable. The lao2ipa comparison [41325800724](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41325800724) PASS and reports 0/37 exact implementation matches (31 tone-only, 2 offglide, 4 segmental/vowel differences).
- Goruut runtime-probe harness and exact-head CI: **DONE_VERIFIED**. Production phonology remains **PARTIAL/BLOCKED**: no independent expert-adjudicated Lao IPA gold (0), repeated random homograph selection, missing/partial outputs, and unresolved `weights9.bin.zlib` warning. MekongPhon remains an external source-attested diagnostic, not gold; no permanent data/model import.
- No local checkout was available in this session; all reported engineering verification is from the exact-head and post-merge GitHub Actions runs. See the runtime audit above for artifact hashes and detailed boundaries.


## Linguistic completion register — 2026-11-01

- Current verified `main` baseline: `6f607d7ab4d432fd8491a5fcee32186e4269fc32`; latest exact-main engineering workflow: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41326457758 (success). See the linked current audit register for the verified status and next acceptance criteria: [Linguistic completion register](audits/current/LINGUISTIC-COMPLETION-REGISTER-2026-11-01.md).
- Reconfirmed `data/benchmark/gold.tsv` contains only its header. Independent expert-adjudicated lexical IPA gold remains **0**; empirical accuracy remains **null**. No external source-attested labels or engine outputs are promoted to gold.
- The register separates implementable repository work from external expert, primary-source and licensing blockers. Preserve existing canonical plans, registries, tests and generated data; do not create parallel corpora or weaken fail-closed behavior.
- No local checkout was available for this pass. GitHub Actions provide exact-main engineering evidence only; they do not prove linguistic accuracy, manual accessibility QA or legal permissions.
## Current master-matrix status override — 2026-11-01

The following current statuses supersede older checkpoint rows above where they conflict; historical evidence remains preserved.

| Task | Current status | Current acceptance boundary |
|---|---|---|
| LAO-CORPUS-001 | BLOCKED | Gold TSV is header-only; no independent expert-adjudicated lexical IPA gold; accuracy=null. Requires licensed/source-attributed material, dialect and IPA convention, independent annotation and adjudication. |
| LAO-PARSER-001 | PARTIAL | Core structural guards are implemented; complete lexical segmentation and exhaustive source-backed coda/cluster coverage remain open. |
| LAO-VOWEL-001 | PARTIAL | Registry/parser coverage exists; source-level verification of all spelling variants and contexts remains open. |
| LAO-CODA-001 | PARTIAL | Registered coda cases are tested; inventory-wide source review and disputed representations remain open. |
| LAO-TONE-001 | PARTIAL | Tone selector contracts and mark-order guards are implemented; dialect-scoped rule adjudication and acoustic contour validation remain open. |
| LAO-UKR-001 | PARTIAL | IPA-first target mapping exists for a subset; independent expert review and broader adjudicated target examples remain open. |
| LAO-G2P-001 | DONE_VERIFIED (harness only) | Goruut/other comparisons are diagnostics; no production engine selected and no accuracy claim. |
| LAO-UI-001 | TODO | Manual deployed visual, keyboard, screen-reader and mobile QA not evidenced by CI. |
| LAO-RELEASE-001 | DEFERRED | Do not publish a release until P0 linguistic evidence gates close and owner authorizes it. |


## IPA gold corpus implementation checkpoint — 2026-11-01

### Current task ledger

| Task | Status | Evidence / remaining acceptance |
|---|---|---|
| IPA-GOLD-SCHEMA-001 | DONE_VERIFIED | Six versioned JSON Schemas; empty JSONL templates; validator and regression tests in exact-head CI |
| IPA-GOLD-DOUBLE-ANNOTATION-001 | PARTIAL | Enforces two distinct annotators and third independent adjudicator; actual blind collection needs qualified human annotators and a controlled intake channel |
| IPA-GOLD-ADJUDICATION-001 | PARTIAL | Agreement/resolved/unresolved semantics and rationale validation implemented; no real adjudicated rows exist |
| IPA-GOLD-SPLIT-001 | DONE_VERIFIED | Deterministic SHA-256 split assignment, preserves frozen assignments, prevents lexeme-group leakage; current manifest empty |
| IPA-GOLD-EXPORT-001 | DONE_VERIFIED | Exports only adjudicated, redistributable rows into existing benchmark TSV; current export has header only |
| IPA-TYPED-BENCHMARK-001 | DONE_VERIFIED | PHONEMIC / PHONETIC_BROAD / PHONETIC_NARROW retained; type mismatch cannot count as exact match |
| IPA-GOLD-RELEASE-GATE-001 | PARTIAL | Tag/manual workflow requires 100/25/25 adjudicated split rows and rights; owner must require the check in release rulesets/procedure |
| LAO-TONE-RHYME-RESEARCH-001 | PARTIAL | New Vientiane source-grounded workpack; still needs primary-source table extraction, dialect/audio adjudication and full tone × rhyme evidence matrix |
| LAO-LABIALIZED-ONSET-001 | BLOCKED | Enfield/Gedney-Hudak analysis conflict needs direct primary-source reconciliation and speaker evidence before choosing /kw/ vs /kʷ/ |
| LAO-UKRAINIAN-IPA-ADAPTER-001 | PARTIAL | Existing adapter retained; labialized-onset candidates need adjudicated IPA and expert Ukrainian review |

### Evidence boundary

`data/benchmark/records.jsonl`, `annotations.jsonl`, `adjudications.jsonl`, and `splits.jsonl` are empty templates. `gold.tsv` is header-only; independent expert gold=0 and accuracy=null. Ueda (1994) supports a five-category central Vientiane model with phonemic vowel length and nine finals, but does not substitute for lexical expert gold or acoustic speaker coverage. No IPA labels were added.

See [IPA gold protocol](ipa-gold-corpus.md) and [Lao phonology research workpack](audits/current/PHONOLOGY-RESEARCH-WORKPACK-2026-11-01.md).

### Additional rights and export controls

| Task | Status | Acceptance / remaining work |
|---|---|---|
| IPA-GOLD-RIGHTS-001 | DONE_VERIFIED (mechanism) | Approved license registry, per-record rights evidence, rejection of unregistered/non-redistributable licenses; legal verification of future source-specific records remains required |
| IPA-GOLD-PROVENANCE-EXPORT-001 | DONE_VERIFIED | Gold TSV and benchmark rows retain source ID, license ID and rights-evidence locator |
| IPA-GOLD-BLIND-INTAKE-001 | BLOCKED | Requires external controlled intake; public GitHub history cannot provide blind annotation |

The rights registry does not itself grant permission. Each real source still needs its exact license/permission verified by a responsible curator, and share-alike/attribution terms must be honored in distribution.


### 2026-11-01 follow-up — validator and research evidence

- IPA-GOLD-SCHEMA-001 remains DONE_VERIFIED (mechanism), now with runtime/schema parity checks: closed object properties, mandatory annotation notes, string uncertainty arrays, ISO dates and optional field types.
- IPA-TYPED-BENCHMARK-001 remains DONE_VERIFIED (mechanism): adjudicated gold requires a valid IPA kind; missing/different prediction kinds cannot score as exact matches or enter CER.
- Ueda (1994) supports the five-category central Vientiane tone baseline and rhyme structure. Erickson (2001) argues Lao labialized consonants are unit phonemes; this supports preserving /kʷ/ as a typed segment, not rendering it as a confirmed Ukrainian sequence.
- Independent expert gold remains 0; gold.tsv remains header-only. No IPA entries or Ukrainian labialized-onset mappings were invented.


### Research artifact — Lao

- [LAO tone–rhyme evidence matrix](audits/current/LAO-TONE-RHYME-EVIDENCE-MATRIX-2026-11-01.md): source-derived central Vientiane baseline, explicit unknown tone × rhyme cells, unit-labialization evidence and unresolved Ukrainian target mapping.
- The matrix does not create gold IPA or assert a full tone-mark × coda rule table.


## 2026-11-01 implementation and verification closeout

- Starting main SHA: 6f607d7ab4d432fd8491a5fcee32186e4269fc32 (main remains unchanged).
- Implementation branch: feat/ipa-gold-corpus-20261101-review.
- Comprehensive PR: [#98](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/98); PR-head implementation checkpoint SHA: 3c7050e1589018e2bdacd512b363d83d1905ea6e.
- PR CI: [verify](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41337403690) SUCCESS — 134 Python tests; Node/browser suites 50 + 23 + 27 + 7 passed; independent-corpus validation, evidence audit, generated-data reproducibility and production build passed.
- This branch includes the previous documentation-only PR #97 in full; #97 was closed as superseded after its content was verified in #98. No branch was deleted.
- Existing feature branch feat/independent-ipa-gold-corpus-20261101 was left untouched because its history is substantially broader; the narrower review branch is the PR source.
- No local checkout was available; all verification claims above are GitHub Actions evidence, not local command runs.

### Final task ledger

- Corpus schemas/runtime validator, license registry, frozen group-safe splits and typed benchmark: DONE_VERIFIED (implementation and CI only).
- Actual independent expert annotations and adjudicated gold: BLOCKED — no qualified annotators or adjudicated source dataset supplied; gold.tsv remains header-only, gold count 0, accuracy null.
- Tone × rhyme acoustic coverage and labialized-onset Ukrainian mapping: PARTIAL/BLOCKED — see the Lao evidence matrix; Ueda is one-speaker evidence and conflicts analytically with Erickson on C+w/labialization.
- Release gate: PARTIAL — count, rights, adjudication and split checks exist and fail closed on empty gold; project owner must require the gate in repository rulesets/release procedure, and feature-coverage thresholds require an expert-approved matrix.
- Manual UI/accessibility review: TODO.

**Readiness:** research infrastructure is substantially improved; the language system remains a research prototype, not production/release-ready.


## 2026-11-01 final IPA-kind consistency verification

- Added fail-closed cross-annotation consistency: both independent annotations for one record must use the same `ipa.kind`, and a `RESOLVED` adjudicated result must preserve that kind. This prevents phonemic-vs-phonetic representation differences from being misclassified as pronunciation disagreements.
- Regression evidence: both new tests failed against the pre-fix validator on the test-only commit, then passed after the validator change.
- New task `IPA-GOLD-REPRESENTATION-KIND-001`: **DONE_VERIFIED** (mechanism and exact-head CI). Blindness, annotator qualifications and independent adjudicator competence remain external operational evidence, not properties CI can prove.
- Final PR head: `0b348d191e93e15b543d95538daccf8490e8239c`; CI run [41338456936](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41338456936) SUCCESS — 137 Python tests; Node/browser suites 50 + 23 + 27 + 7; data/evidence audit, generated-data reproducibility and production build passed.
- The Lao evidence matrix remains bounded to central/Vientiane source analyses; no automatic labialized-onset Ukrainian mapping was added.
- Gold remains zero; `gold.tsv` remains header-only; empirical accuracy remains null. No IPA labels were generated.


## CI action runtime modernization — 2026-11-01

- Status: `DONE_VERIFIED` (CI maintenance only; no phonological or transcription behavior changed).
- Updated all five workflow files to the current Node.js 24-compatible major releases: `actions/checkout@v7`, `actions/setup-python@v7`, `actions/setup-node@v7`, `actions/setup-go@v7`, and `actions/upload-artifact@v7`. Existing Pages actions remain at `configure-pages@v6`, `upload-pages-artifact@v5`, and `deploy-pages@v5`.
- Exact branch head: `622159afec448906be91e79515e761c87ac3e405`.
- Exact-head verification: [verify run 41339601530](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41339601530) SUCCESS; [optional external-G2P run 41339601524](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41339601524) SUCCESS; [optional Goruut run 41339601526](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41339601526) SUCCESS.
- Verified workflow coverage: 137 Python tests, repository evidence/data audit, browser/Node suites, generated-data reproducibility, production build and built-page/relative-asset checks all passed on the exact head.
- Local checkout was unavailable; verification evidence is GitHub Actions on the exact branch head. The gold corpus remains empty and empirical accuracy remains unmeasured.


## Frozen split-manifest schema parity — 2026-11-01

- Status: `DONE_VERIFIED`.
- Review found that `assign-splits` accepted unknown properties in existing split rows even though the split JSON Schema is closed; the generator could silently discard those fields when rewriting the manifest.
- RED evidence: regression `test_assign_splits_rejects_unknown_properties_in_existing_manifest` failed as expected on test-only commit `945c81b4b4ddb4f48517549353f5a3e14b26bcad` ([run 41340243504](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41340243504)).
- GREEN implementation: shared `SPLIT_PROPERTIES` is now used by both cross-file validation and `assign-splits`; the generator rejects unknown fields instead of dropping them. Code commit: `af97613ae959b59825d1cb6c863ad85b3b5a44d2`.
- Exact-head verification: [PR verify 41340390805](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41340390805) SUCCESS and [push verify 41340385157](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41340385157) SUCCESS — 138 Python tests; browser/Node suites, data/evidence audit, generated-data reproducibility and production build passed. Optional external G2P and Goruut checks also passed on this head.
- Shared implementation and regression test are byte-identical across Lao, Khmer and Burmese branches. No corpus rows or IPA labels were added; independent gold remains zero and accuracy remains null.


## Product-corpus license eligibility — 2026-11-01

- Status: `DONE_VERIFIED` (policy enforcement; no source corpus or license grant was changed).
- Review found that the license registry accepted `redistributable: true` together with `commercial_use: false/null` or unknown attribution/share-alike terms. That could make a non-commercial or legally incomplete entry eligible for the product corpus if the registry were misconfigured.
- RED evidence: the new runtime and schema-contract tests failed on test-only commit `74b2349e7054950078f8d875103a30972b9bd7be` ([run 41340769858](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41340769858)).
- GREEN implementation: a redistributable license must explicitly set `commercial_use: true` and boolean `attribution_required` + `share_alike`; the JSON Schema now encodes the same conditional rule. Code/schema commit: `9d3cae33d742f86b9b9e741669da892504ef3dee`.
- Exact-head verification: [PR verify 41340903259](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41340903259) SUCCESS and [push verify 41340897734](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41340897734) SUCCESS — 140 Python tests; browser/Node suites, evidence/data audit, generated-data reproducibility and production build passed. Optional external G2P and Goruut diagnostics also passed.
- This is a conservative product-corpus eligibility rule, not a legal opinion about all uses of these licenses. Each real source still needs human rights review. No IPA gold rows were added; independent gold remains zero and accuracy remains null.


## Release-gate threshold validation — 2026-11-01

- Status: `DONE_VERIFIED`.
- Review found that the CLI accepted zero/negative `--min-train`, `--min-dev` and `--min-test` thresholds. That could let an operator weaken a release gate below a meaningful non-empty split requirement.
- RED evidence: the six invalid threshold cases (0 and -1 for each split) failed as expected on test-only commit `5e34cf8cbce93ba1cc1bdc82b2de260c88b403de` ([run 41341504442](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41341504442)).
- GREEN implementation: all three minimums must be positive integers. Invalid threshold configuration is added to the gate's aggregated findings rather than raised before corpus checks, preserving diagnostics for other blockers. Final code commit: `44c9de1804f9de47a72f297aa5ed544d90d3629e`.
- Exact-head verification: [PR verify 41341723054](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41341723054) SUCCESS and [push verify 41341719433](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41341719433) SUCCESS — 141 Python tests; browser/Node suites, evidence/data audit, generated-data reproducibility and production build passed.
- The configured release-gate defaults remain train=100, dev=25, test=25. No gold rows or IPA labels were added; independent gold remains zero and accuracy remains null.


## Controlled IPA gold acquisition checkpoint — 2026-11-01

- Added `docs/ipa-gold-collection-playbook.md` on `feat/ipa-gold-corpus-20261101-review`. This defines a human-led 30-lexeme process pilot, one predeclared pronunciation profile and IPA convention per corpus version, a curator, two blind independent annotators, and a third independent adjudicator. It sets explicit start/pilot-accepted/benchmark-ready gates and distinguishes pilot data from held-out evaluation.
- This is a protocol/documentation deliverable, not evidence that annotators have been recruited or that any IPA gold has been collected. The four JSONL corpus inputs remain empty; no gold labels or accuracy claims were added.
- External source lead: MekongPhon (LREC 2026) reports 367k Lao and 1.3m Khmer orthography–IPA pairs. It is recorded only as a candidate external reference. Its dataset-specific license, variety/profile, IPA convention, provenance, verification method, and overlap with engine development data must be checked before use. The LREC proceedings CC BY-NC-4.0 notice does not establish the dataset license. https://lrec.elra.info/lrec2026-main-129
- Khmer additional lead: chemvatho/Khmer-acoustic-model reports a 29,204-entry IPA dictionary and states dictionary data are CC BY-SA 4.0, distinct from MIT code/model. Per-entry provenance, dialect, IPA consistency, exact version and actual reuse rights still require inspection before importing. https://github.com/chemvatho/Khmer-acoustic-model
- Lao sampling guidance distinguishes Vientiane from other profiles and preserves lexical tone separately from contextual F0 effects; sources include Yanagimura (2013) and EURPhon profiles. Khmer guidance distinguishes Phnom Penh vowel/coda effects and variable /r/-loss. Burmese guidance keeps competing tone/prosody analyses explicit and requires source-table transcription to be independently checked before annotation.
- Current blockers: recruit/confirm two qualified annotators and one independent adjudicator per language; choose and approve target variety/convention; identify rights-cleared pilot lexemes; test a blind intake channel; verify candidate external datasets before use. Burmese additionally needs specialist approval of its prosodic transcription convention and source extraction. These are human/source/rights dependencies, not additional automation tasks.
- No repository test was run for this documentation-only checkpoint; existing CI evidence belongs to the preceding code head. Re-run exact-head CI after the documentation commits before merge.


## External corpus provenance audit — 2026-11-01

- Inspected https://github.com/byu-matrix-lab/MekongPhon. Its pipeline README describes SEAlang frequency lists, IPA scraping, minor lexicon post-processing, OPUS sentence downloads, lexicon train/eval splits, and trie-based sentence conversion from word-level IPA entries. Treat this as a large external orthography–IPA resource and possible comparator, not automatically as independent sentence-level phonetic gold.
- The upstream repository root LICENSE path was not present in the inspected tree. Dataset-specific redistribution permission, source terms, variety, IPA conventions, human verification/correction process, exact data files and overlap with our engine sources remain unverified. Do not import or redistribute any of it until those are resolved. Proceedings CC BY-NC-4.0 and Apache-2.0 model-card licenses do not license the underlying dataset by implication.
- Khmer Acoustic Model dictionary remains a candidate external comparator only; its README states dictionary CC BY-SA 4.0 and claims native-linguist validation, but per-entry provenance, variety, IPA convention and exact version require inspection.
- Burmese audio lead: Oo et al. (LREC 2020) speech corpus is described as 2,528 utterances from 20 female speakers with manual segmentation, plus G2P/normalization grammars. This is not IPA gold; inspect primary source, audio/transcript rights, consent, variety and metadata before considering it as lawful audio material for expert re-transcription.
- No data files were imported and no IPA labels were added. Corpus remains empty and benchmark accuracy remains null.


## Controlled IPA acquisition documentation CI — 2026-11-01

The documentation-only playbook, corpus-guide and handoff changes at the preceding branch head were checked by GitHub Actions. Lao: verify run 41343495676 SUCCESS; optional external G2P 41343495667 SUCCESS; optional Goruut 41343495681 SUCCESS. No language-engine runtime or gold data changed. This validates the repository state, not the linguistic correctness of future annotations. Pages deployment and release-gate workflow were not run.


## Source acquisition update — 2026-11-01

- **New candidate:** Common Voice Scripted Speech v27.0 Lao. Official catalog lists locale `lo`, CC0-1.0 and an 8.93 MB MP3 archive: https://commonvoice.allizom.org/en/datasets. The Common Voice dataset documentation says Scripted Speech consists of pre-written sentences read by contributors and community-validated: https://github.com/common-voice/cv-dataset/tree/main/datasets/scripted-speech. Archive size is not a clip/speaker count; inspect the exact v27.0 manifest before selecting any items.
- **Evidence boundary:** Common Voice contains sentence-level recordings/transcripts, not IPA. The catalog does not establish Vientiane dialect, speaker profile or citation-form pronunciations. Use it only for supplementary contextual audio/candidate discovery until metadata is inspected. For the lexical G2P gold, prioritize consented citation-form recordings from confirmed Vientiane speakers.
- The existing MekongPhon decision is unchanged: candidate external comparator only, not admitted gold. No external labels or audio were imported.
- `LAO-GOLD-001` remains `BLOCKED`; 0 independent gold rows, accuracy `null`. Next acceptance step: inspect the v27.0 manifest, confirm profile coverage, then freeze 30 attested lexemes and a citation-form recording protocol with recruited experts.


## Common Voice v27.0 exact manifest audit — 2026-11-01

Inspected the official release manifest: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-27.0-2026-09-11.json. Lao: 223 clips; 193 validated; 16 contributor IDs; 0.35 validated hours (0.40 total). No named accent/variant metadata; contributor gender metadata is 88.79% male and 11.21% unspecified. Manifest locale checksum: `3fe87d019e65ac7e97806390698804bb60dec02444cba372706739dd8fb260b6`.

**Decision:** useful only as a small contextual-audio/process-pilot candidate. It cannot establish Vientiane profile or balanced speaker coverage and is not IPA gold. Use only if specialist approves the profile and 30 suitable validated tokens exist; otherwise prioritize controlled citation-form recordings. No audio/labels imported; gold remains 0, accuracy null.


## Final exact-head verification — 2026-11-01

Branch `feat/ipa-gold-corpus-20261101-review`, source-audit content commit `440975c82c5005a24952ce883cea269aa3cb3198`. Lao exact-head CI: verify [41345121935](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41345121935) SUCCESS; optional Goruut [41345121928](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41345121928) SUCCESS; optional external G2P [41345121943](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41345121943) SUCCESS. Core job passed corpus structure validation, repository data/evidence audit, Python tests, browser engine tests, browser data generation/reproducibility, and built-pages/relative-asset checks.

These checks validate the committed repository and its automated engineering contracts. They do **not** validate the linguistic correctness of future human annotations, create gold labels, or change the release blocker. Gold remains empty and accuracy remains null.


## Follow-up handoff-head CI — 2026-11-01

The subsequent documentation-only handoff/register state at commit `072713627185ec5a3d0eaa2eb29fc23aa0cca77f` was also checked on its exact head: verify [41345372448](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41345372448) SUCCESS; optional Goruut [41345372474](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41345372474) SUCCESS; optional external G2P [41345372469](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41345372469) SUCCESS. These runs validate the updated documentation and existing automated checks, not future IPA annotations. Any later branch update must be checked again on its new exact head.


## Open-rights state consistency fix — 2026-11-01

- Code review found that a source could pass corpus validation with `rights_status: OPEN` but `redistributable: false`. The export and release gate would later exclude/reject it, but the canonical record itself was contradictory.
- Added a test-first regression. Test-only commit `f50619febaf7b75d5d1c65973a6cb1b1ba241973` failed as expected in the language CI because validation incorrectly returned success for that contradictory state.
- Added the fail-closed Python validation and matching conditional in `schemas/ipa-gold-record.schema.json`; regression also asserts the schema condition. Exact code/schema head: `4e4327e7bfdf0789c6a67b99a2b53e2bdbbc772b`.
- Exact-head CI [41347942661](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41347942661) passed: 142 Python tests; Node/browser suites 50 + 23 + 27 + 7; data/evidence audit, generated-data reproducibility and production build passed; optional Goruut and external G2P passed.
- No external corpus, restricted source data, IPA label or benchmark record was imported or created. Gold remains 0; `gold.tsv` remains header-only; empirical accuracy remains null.

## Exact current-head verification and handoff reconciliation — 2026-11-01

- Verified default branch `main` at `6f607d7ab4d432fd8491a5fcee32186e4269fc32`; work branch `feat/ipa-gold-corpus-20261101-review` at `5e5f3de73fa96696e8087220c24c5d245f38797d`. GitHub compare reports **83/84/82 commits ahead respectively and 0 behind** (see the repository's PR compare; no main commits need porting at this checkpoint).
- Exact current-head GitHub Actions core run: [41348202260](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41348202260) — SUCCESS. 142 Python tests; Node/browser suites 50 + 23 + 27 + 7; repository data/evidence audit, generated-data reproducibility and production build passed. Optional Goruut and external Lao G2P diagnostics passed.
- These are hosted CI results. No local checkout or local test execution is claimed. Optional G2P/Goruut/Epitran checks are diagnostics only and do not establish linguistic correctness.
- The current branch contains the open-rights invariant: `rights_status=OPEN` requires `redistributable=true` in both the Python validator and `schemas/ipa-gold-record.schema.json`, with a regression test.
- Independent expert-adjudicated gold remains **0**; `gold.tsv` remains header-only; empirical accuracy remains **null**. Engineering CI does not close human annotation, profile/convention approval, or linguistic validation gates.
- This entry supersedes earlier handoff statements that described the documentation/code checkpoint as awaiting exact-head CI. The PR description may contain older or superseded SHA references; the branch ref and exact-head run above are authoritative.


## Cross-repository validator cleanup checkpoint — 2026-11-01

- Methodology review: the repository's pinned references in `AGENTS.md` already capture the relevant practices from Superpowers (test-first changes and evidence-gated verification), mattpocock/skills (clear module seams and behavior-focused tests), and Ponytail (small complete diffs and connected-code review). They remain methodology references, not runtime dependencies; no external skill bundle was copied into the product.
- Removed four consecutive duplicate nested-object validation calls from `scripts/ipa_gold_corpus.py` (orthography, profile, source, and rights_evidence). This removes redundant work without changing the contract. The resulting file has the same blob SHA across all three repositories: `a072297e320b4b91a36c59fc90328b6ff98d2a5f`.
- Code commit: `7eea774803654372e7d400cd1fde7c9079c23a64`. - Core PR CI: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41354242607 (SUCCESS); core push CI: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41354237853 (SUCCESS); optional language diagnostics: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41354242594, https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41354242625 (SUCCESS).
- No schema, source data, linguistic rule, IPA label, or gold row changed. Independent expert-adjudicated gold remains 0; accuracy remains null. The next substantive blocker is still qualified target-variety annotation and adjudication, not more validator scaffolding.


### Upstream methodology review — follow-up 2026-11-02

- **mattpocock/skills v1.3.2**: `d1478fcb140db0b93c0c8df17bcfd311844749d0` (released 2026-10-29). Applied the relevant improvements: standards review reads repository standards and reports separately; spec compliance and repository standards are separate review axes; bug-diagnosis RED evidence must prove the intended mutation changed relevant source; issue/PR tracker operations follow repository templates and ownership boundaries.
- **Superpowers 7.0.1** remains pinned at `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b`; its current workflow guidance reinforces preserving untracked work when worktree cleanup refuses and keeping human-authored report sections genuinely human-authored. The October 20 template changes are included in the reviewed 7.0.1 lineage.
- **Ponytail 5.3.3** remains pinned at `7801d061243d7b753bad0e0b3c057cd250b11755`. Upstream `main` advances to `96608e078b2d5ea607c5c3b8b5a54d1c1fba6846`; the inspected post-pin change only adds a README product/logo mention, not engineering-method guidance, so the method pin remains appropriate.
- No upstream skill bundle, code, dependency, dataset, or runtime integration was copied. These instructions are a selective adaptation, not a claim that third-party tools are installed.


## Exact-head verification — methodology refresh 2026-11-02

- Documentation and agent guidance checkpoint: `d964db76a4228f2a7f84138ef69cbe1ae8cb7086`.
- [verify 41358587062](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41358587062) completed SUCCESS on this exact commit; full verify workflow.
- Optional diagnostic runs [41358587063](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41358587063) and [41358587151](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41358587151) also completed SUCCESS. These diagnostics are not accuracy evidence.
- The current branch has one subsequent documentation-only evidence-register commit; its exact-head CI is recorded in the final session report. No engine, linguistic rules, IPA labels, gold records, datasets, or runtime dependencies were changed.


## Adjudication schema/runtime parity correction — 2026-11-02

- Found a real contract mismatch: `schemas/ipa-gold-adjudication.schema.json` requires `final_ipa` (nullable), but the Python validator used `row.get("final_ipa")` and therefore accepted an omitted key for `UNRESOLVED`.
- Test-first evidence: test-only commit `2750382302a6f769be951f96587b04502d9900c6` failed as intended on exact-head PR CI [41407007210](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41407007210); the runtime returned success for a malformed adjudication and the new regression failed.
- Fix: `7c0e758776262c8415116d6a404626d061642657` now rejects a missing `final_ipa` property for every decision; unresolved cases must explicitly provide `null`. Exact-head PR CI [41407108435](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41407108435) SUCCESS. 145 Python unittest tests; browser engine tests, generated-data reproducibility, evidence audit and production build passed.
- Optional diagnostic runs: [41407108369](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41407108369), [41407108418](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41407108418) — SUCCESS.
- This is validator/schema parity only. No linguistic rules, IPA labels, gold records or source datasets changed; independent expert gold remains 0 and accuracy remains null.


## Unresolved adjudication positive-path verification — 2026-11-02

- Added explicit positive-path coverage proving that `UNRESOLVED` with a present `final_ipa: null` remains valid; omitted `final_ipa` is rejected by the new runtime guard. Test commit `dbbac42d4a4879d0bf340027037a3edba60063d2`.
- Exact-head PR CI [41407386614](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41407386614) SUCCESS. 146 Python unittest tests; browser engine tests, generated-data reproducibility, repository evidence audit and production build passed.
- Optional diagnostic runs: [41407386667](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41407386667), [41407387018](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41407387018) — SUCCESS.
- No linguistic rules, IPA labels, corpus records, datasets or empirical metrics changed. Independent expert gold remains 0; accuracy remains null.


## External G2P benchmark and engine coverage audit — 2026-11-02

A source-backed audit was added at [docs/research/external-g2p-benchmark-and-engine-coverage-2026-11-02.md](research/external-g2p-benchmark-and-engine-coverage-2026-11-02.md). It separates declared engine language support from verified phonological coverage, records language-specific external benchmark resources, defines a reproducible held-out evaluation protocol, and explicitly does not claim a score for this repository. No external engine output was promoted to IPA gold.

Current key findings:
- Epitran and Goruut both declare this language, but both remain comparators only; their public support lists do not establish complete project-profile coverage.
- The audit records engine-specific limitations and the phonological feature inventory that must be evaluated.
- The next step is a pinned, same-input, held-out benchmark with independent expert references and feature-specific metrics; exact model/dataset versions and provenance must be recorded before execution.

No runtime engine benchmark was run in this documentation update. Hosted CI verifies repository engineering, not linguistic correctness or benchmark accuracy.


## External engine smoke evidence — 2026-11-02

Detailed methods, benchmark context, limitations and per-feature acceptance requirements: [external G2P benchmark and engine coverage audit](research/external-g2p-benchmark-and-engine-coverage-2026-11-02.md).

Lao: lao2ipa 1.0.0, 37 engineering cases, 0/37 external fixture matches, 31 tone-suffix-only + 6 segmental/offglide mismatches; Goruut 100 source-attested rows, 4/100 exact matches, 81 outputs, 19 failures, 47 complete/34 partial/19 unknown coverage, 14 unstable engineering outputs. No independent gold; accuracy=null. Runs: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41409083914 and https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41409083978.

These are raw-output concordance/coverage diagnostics, not accuracy measurements. All independent gold counts remain zero and accuracy remains null. The missing `weights9.bin.zlib` diagnostic in Goruut's logs is recorded for investigation. Declared language support is not accepted as proof of adequate coverage. No gold labels or production rules were changed based on these runs.


## Benchmark provenance correction — 2026-11-02

Goruut was fetched from the upstream source snapshot `b224bde` during the hosted probe, not pinned to a release tag; the lao2ipa comparator was pinned to 1.0.0.

The detailed research audit is authoritative for engine versions, benchmark limitations, and measured diagnostic values. Do not describe the Goruut run as release-pinned; it used the captured upstream source revision stated above.


## Verification checkpoint for the 2026-11-02 external-engine audit

Research audit and completion register are now updated. Last register commit before this handoff update: `0955f7d8ed580c671a620fea6fa0798655e74a40`.

Core verification and both external comparator workflows passed on the same code state before the final register-only documentation commit: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41409303714 (verify), 41409303313 (lao2ipa diagnostic), 41409303333 (Goruut raw-output).

The commits after those workflow runs changed only research-audit / handoff / completion-register documentation, not executable code. Do not treat hosted diagnostic jobs as gold evaluation: all independent gold counts remain zero. The current review branch remains ahead of `main` and has not been merged.


## Final exact-head CI reconciliation — 2026-11-02

The previously pending final-head hosted workflows have now completed successfully on this repository's recorded review-branch head `bcab66e239c7ee52f468786f319164d20d250f5f`. Runs: [verify 41409579371](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41409579371); [Goruut 41409579369](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41409579369); [lao2ipa 41409579481](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41409579481). All listed jobs and steps report SUCCESS. This closes the CI-status uncertainty from the preceding checkpoint; it does not close linguistic validation or gold-data acceptance.

A follow-up inspection of the pinned Goruut source tree at `b224bde02151f8f86d0fe260804e4ca743bda620` confirms that the language-specific dictionary directories for Lao, Khmer Central and Burmese do not contain `weights9.bin.zlib`; the available language assets include the earlier weight files. Therefore the recurring log warning is consistent with an absent upstream language asset in that snapshot, not evidence that our checkout step failed to fetch an existing file. The server still starts and returns outputs, but the precise model-quality impact of the missing file is not established by this probe. Keep it recorded as an upstream model-bundle coverage limitation; do not patch or synthesize model weights locally.

The current review branch remains ahead of `main` and 0 commits behind; no PR was merged and no release was published. Independent expert-adjudicated gold remains 0; empirical accuracy remains null. All external-engine scores remain diagnostic concordance only.


## Final audit-register correction checkpoint — 2026-11-02

The completion register now supersedes the stale action item to locally recover/fix Goruut `weights9.bin.zlib`: the pinned upstream source tree does not publish that file for the three language bundles. The issue is therefore **BLOCKED (upstream dependency)** pending upstream publication or documentation of the intended fallback, not a project-owned file repair. No synthetic weights or substitute model assets were introduced.

The immediately preceding exact-head verification completed successfully on the pre-register-correction commits; the register correction itself changes documentation only. Previous runs: [Lao verify 41411549289](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41411549289); [Goruut 41411549361](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41411549361); [lao2ipa 41411549144](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41411549144). Current branch commit before this handoff checkpoint: `b43075b35e07fa4768ae7bb6e9a0aab74be70538`. The handoff update will trigger fresh branch CI; do not treat these preceding run IDs as verification of the new handoff commit.


## Additional MekongPhon transformer baselines discovered — 2026-11-02

A follow-up source search found published BYU MATRIX Lab Hugging Face checkpoints: `byumatrixlab/lao-ipa-tonal` and `byumatrixlab/lao-ipa-nontonal`, each reported as a 33.6M-parameter BERT encoder–decoder trained from MekongPhon. The tonal model includes tone markers; the non-tonal model explicitly omits them and therefore cannot satisfy the full Vientiane tonal contract. Both model cards cap sequence length at 128. Status: **TODO (reproducible baseline integration)**. Acceptance: pin immutable model revisions and checksums, confirm dataset variety and IPA conventions, run the same held-out lexical-group inputs, measure tone separately from segmental CER and length/coda/boundary errors, and retain raw outputs. No model output is gold. Gold remains 0; accuracy remains null.


## Main publication reconciliation — 2026-11-02

Supersedes earlier handoff statements that the review branch was still ahead of `main` and unmerged: PR [#98](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/98) was merged into `main` as `ed36e7030df4ec8c1b70b50fdcfd6e47e5770d52`; this was the repository's current `main` tip at reconciliation. Exact-head engineering workflows on the PR head passed: verify [41413902679](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41413902679), Goruut [41413902653](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41413902653), and lao2ipa [41413902805](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41413902805). The Pages workflow is configured to deploy from `main`; the public site and post-merge deployment run could not be independently inspected from this session, so deployment status remains **BLOCKED (external verification/network access)**, not claimed successful. No UI/runtime files were changed by this PR. Independent expert-adjudicated gold remains 0 and accuracy remains null; the project is still a research prototype.


## Split-manifest continuation update — 2026-11-03

- PR [#101](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/101) was merged into current `main`; see the post-merge checkpoint below.
- Added a regression test for creating a new, independent split manifest using a new empty JSONL `--splits` input and explicit new seed/version. Updated `docs/ipa-gold-corpus.md` to state that a new `--output` alone does not reset the existing input manifest.
- Exact-head CI [41638528514](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41638528514) SUCCESS — 152 unittest tests; exact-head workflow success.
- Linguistic gold remains 0; gold export remains header-only; empirical accuracy remains `null`. This is split lifecycle/reproducibility engineering, not phonetic validation.


## Manifest-wide split identity integration — 2026-11-03

- PR [#101](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/101) merged by squash into `main` as `ccb6ba44d9448858091306d606a7bba50f19a5de`.
- The change enforces one manifest-wide `(seed, version)` pair across all lexeme groups, preserves the frozen identity when extending a manifest, rejects conflicting explicit overrides and empty explicit CLI values, and requires a distinct empty input manifest for a genuinely new split identity.
- Exact-main push verification: [41643375975](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41643375975) SUCCESS. All steps passed: gold corpus validation, evidence/data audit, Python tests, optional external-G2P CLI checks, browser engine tests, deterministic browser-data regeneration, drift check and built-page asset checks.
- This is a reproducibility/engineering correction, not a linguistic accuracy result. Independent adjudicated IPA gold remains 0; accuracy remains `null`.
- The previously open documentation PRs [#102](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/102) and quality-audit PR [#100](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/100) now each lag current `main` by one commit; they require reconciliation and fresh exact-head checks. Their prior CI successes do not constitute post-merge verification.


## Source-citation port on latest main — 2026-11-03

- Reconciles the relevant research/source changes from superseded PR #102 onto the current default branch after the split-manifest and handoff integrations.
- MekongPhon is added to the Lao source registry and author–year citation. Its 367,000 Lao pairs and under-2% held-out CER are attributed to the paper; dialect/IPA compatibility and corpus redistribution rights remain unresolved.
- Earlier source/citation PR exact-head CI succeeded, but this new branch requires its own exact-head checks. No external labels or model outputs were imported; independent IPA gold remains 0 and accuracy remains `null`.


## Built-site browser regression coverage — 2026-11-03

- Ported the UI/browser quality portion of prior PR #100 onto current main without re-copying its already-merged manifest-wide split implementation. Added four Playwright Chromium checks for visible IPA/Ukrainian output, mixed-script fail-closed behavior, clear/reset, and explicit separation of romanization from IPA-first mode.
- CI now runs the browser tests against the production build; the Pages workflow runs them before deployment and smoke-tests deployed runtime assets. Browser test dependency is pinned to `@playwright/test 1.63.0`; no package-lock is present, so npm's transitive dependency resolution remains less strictly frozen than a lockfile-based `npm ci` workflow.
- Added project glossary, codebase map and issue-tracker guidance for agents; updated AGENTS.md to route future work through the canonical handoff and verified maps.
- This is UI/engineering coverage, not manual visual/accessibility QA or phonetic accuracy. Independent gold remains 0 and accuracy remains `null`. This clean port requires exact-head CI before merge.


## Current repository continuation checkpoint — 2026-11-03

- Verified default branch `main` at `ecd61a110a4ca8b25535570e0baab79c0e567436`.
- Latest exact-main CI: verify 41647974181 SUCCESS; Pages 41647974321 SUCCESS.
- PR reconciliation: PR #100 is closed without merge; its browser/quality portions have been ported to main. No open PRs were returned by the current open-PR query.
- Current engineering state: The latest main includes manifest-wide split identity, source-citation reconciliation, four Playwright Chromium built-site tests, CI and Pages browser gates, and agent context files. `@playwright/test` is pinned but there is no package lock; transitive npm dependency resolution remains less reproducible than `npm ci`.
- Linguistic evidence boundary: 0 independent adjudicated IPA records; gold.tsv header-only; empirical accuracy null. CI and deterministic fixtures verify engineering behavior only; they do not establish pronunciation accuracy.
- Human/research blockers remain: approve the versioned IPA convention; recruit two qualified independent annotators and a separate adjudicator; establish blinded intake; verify source-specific data rights; collect and adjudicate a profile-specific pilot; complete deployed-site manual keyboard, screen-reader, responsive and mobile QA.
- No gold labels, source-derived IPA guesses, phonological rules, or benchmark scores were created in this checkpoint.


## Upstream methodology reference refresh — 2026-11-03

- `obra/superpowers` current `main` remains `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b`, release v7.0.1. The inspected upstream guidance reinforces protecting untracked work, re-reading evidence rather than treating reruns as proof, bounded waits and explicit review/finish accounting. Apply relevant practices; do not import the external repository as a runtime dependency.
- `mattpocock/skills` current `main` is `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`; the latest commit adds a software-factory glossary and example runs. The immutable release reference remains v1.3.2 at `d1478fcb140db0b93c0c8df17bcfd311844749d0`; distinguish release pin from current-main snapshot.
- `DietrichGebert/ponytail` current `main` is `96608e078b2d5ea607c5c3b8b5a54d1c1fba6846`, release v5.3.3 at `7801d061243d7b753bad0e0b3c057cd250b11755`. The post-pin upstream change inspected is a README/product-list addition, not a methodology change.
- No upstream skill files were copied into product/runtime code. These are traceable method references only.

## Continuation — held-out IPA benchmark correction (2026-11-03)

- Base `main`: `7743513495beb1f9c222e6ff14151eb21657fa45`; work branch: `fix/heldout-ipa-benchmark-20261103`.
- Finding: the frozen split manifest existed, but the gold TSV export discarded split identity and the scorer included all adjudicated rows. This could allow train/dev examples into a purported independent evaluation.
- Implemented: export now requires a frozen assignment and emits `split`; the gold TSV header includes the field; benchmark validation requires a valid split, defaults to `test`, and supports explicit `--split train|dev|all` for non-held-out diagnostics. Reports identify the selected split and distinguish all adjudicated rows from the scored denominator.
- Exact code/test-head verification: [verify run 41651864836](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41651864836) SUCCESS on `7d2c37f8ceb9dd77aea2d40a8340a919d66c5b33`, including Python, browser engine, generated-data reproducibility, built-site Chromium and relative-asset checks.
- **IPA-BENCH-SPLIT-001 — DONE_VERIFIED (engineering contract).** Independent expert-adjudicated gold remains 0; `gold.tsv` remains header-only; empirical accuracy remains `null`. No phonetic labels were added.
- Still blocked: two qualified independent annotators, a separate adjudicator, approved IPA convention, controlled blind intake and source-specific rights evidence. Manual visual/keyboard/screen-reader/mobile QA remains TODO.

**Final review:** self-review performed against the complete branch diff and matching implementation across all three repositories (no subagent reviewer is available). The split/export/scoring contract, fail-closed paths, report denominator, tests and docs were inspected; no Critical/Important defect was identified. PR remains open for owner review; no shared-branch merge was performed.

## Frozen split manifest provenance — 2026-11-03

The export and benchmark now preserve and validate the complete frozen split identity, not only the bucket name: `split`, `split_seed`, and `split_version`. Every adjudicated row must carry non-empty seed/version metadata, and the benchmark rejects a TSV that mixes manifest identities. The report exposes the manifest seed/version and selected scoring split. This makes the evaluated test partition traceable to one exact manifest; it does not create linguistic gold or change the current zero-row accuracy status.


## Empty prediction dataset guard — 2026-11-03

A further benchmark review found that a header-only prediction TSV exited successfully and emitted a report with no engine entries. This could be mistaken for a completed evaluation even though no engine had been evaluated. Added a regression test and a fail-closed CLI guard requiring at least one prediction row. The guard runs after gold/split-manifest validation so existing malformed-manifest diagnostics remain specific. This does not change the treatment of missing rows within a named engine: those remain in its denominator. Exact-head verification: RED: [41655160456](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41655160456). Final exact-head verify: [41655452782](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41655452782) SUCCESS. The benchmark guard is DONE_VERIFIED as an engineering input-integrity check; no gold rows or accuracy claims were added.


## Continuation — whitespace-only benchmark identifiers (2026-11-03)

A code review found that truthiness-only identifier checks accepted whitespace-only gold IDs, prediction IDs and engine names. Such values could create visually empty keys and make malformed prediction rows look like a named engine. Validation now rejects identifiers whose trimmed value is empty while preserving non-empty identifiers verbatim for exact matching. Regression tests cover each field separately.

- Test-first RED for whitespace-only gold IDs: [workflow run 41660752360](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41660752360) FAILED on the new regression as expected.
- Test-first RED for prediction engine/ID fields: [workflow run 41662058993](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41662058993).
- Final exact-code-head verification: [workflow run 41662219515](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41662219515) SUCCESS; 159 Python tests and 4 built-site browser tests passed.
- Verified implementation commit: `dd8a06b30cfb17a8cb51d33cc902eca44385bc70`; exact-code-head CI [workflow run 41662219515](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41662219515) SUCCESS.
- **IPA-BENCH-IDENTIFIERS-001 — DONE_VERIFIED (engineering input-integrity guard).** No linguistic labels, gold records or accuracy claims were added.

## Continuation review — Python/browser Lao segmentation contract (2026-11-03)

A cross-runtime review identified a concrete difference that must not be papered over as parity: Python `segment_syllables` splits only at whitespace/U+200B, while browser `analyzeWord` performs dynamic longest-fully-parsed segmentation inside each whitespace-delimited token and preserves selected ASCII passthrough characters. The Python public API is documented as syllable-oriented, so this is not yet proven to be a defect; it is an unresolved contract boundary.

- Tracked as [issue #116](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/issues/116).
- **LAO-PY-BROWSER-SEGMENTATION-001 — PARTIAL / contract decision required.** Acceptance: explicitly decide whether the APIs share segmentation semantics, add shared fixtures for isolated/unspaced/space-delimited/ZWSP/punctuation/malformed inputs, compare source reconstruction and statuses, then either implement parity or document the deliberate API boundary.
- No phonology, IPA, or Ukrainian mapping rules were changed. No gold labels or accuracy claims were added.


## Resolution — Python/browser Lao segmentation contract (2026-11-03)

- **LAO-PY-BROWSER-SEGMENTATION-001 — DONE_VERIFIED (contract clarification).** The Python package is intentionally syllable-oriented; the browser instrument additionally performs conservative within-token syllable segmentation for phrase input. Neither behavior claims lexical word segmentation, and the two runtime outputs are not a parity oracle for unspaced multi-syllable text.
- Public contract documented in [README.md — Runtime segmentation contract](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/blob/main/README.md#runtime-segmentation-contract).
- Tracking issue [#116](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/issues/116) closed as completed after documentation was merged in [PR #117](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/117), merge commit `2750153bd49e11c3c74ac2cc515acc750f90fae0`.
- Exact PR-head verification: [41716613666](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41716613666) SUCCESS — repository data/evidence audit, Python tests, browser engine tests, canonical browser-data regeneration/drift, real Chromium built-site tests, and built-page/relative-asset checks.
- No production parser, phonology, IPA, or Ukrainian mapping rule changed. Phrase segmentation remains a browser convenience and is not a solved lexical segmentation problem. Future changes to either runtime contract require runtime-specific regression coverage and an update to the public contract.


## Research unblock checkpoint — 2026-11-03

- Prospective language-specific expert/researcher leads and additional candidate resources are recorded in docs/ipa-gold-collection-playbook.md with primary-source links and explicit limits.
- These are leads only: no one has been contacted or recruited; no IPA convention has been approved; no rights have been granted; no IPA labels were generated.
- The 30-item pilot remains BLOCKED until the acceptance conditions in the playbook are met. Candidate lexicon entries, phonetic respellings, model outputs, orthographic transcripts and source descriptions are not gold IPA.
- The next external action is to contact a qualified prospective reviewer and request nominations for two independent annotators plus a separate adjudicator; separately complete item-level rights review and blind-intake dry run.


## Continuation update — Lao external G2P provenance and artifact integrity (2026-11-03)

- **LAO-G2P-REPRO-001 — implementation in progress pending exact-head CI:** the optional `lao2ipa==1.0.0` diagnostic now captures SHA-256 identities for its fixture and harness, Python version/implementation/platform, optional GitHub source revision, and exact external package version. It refuses a different `lao2ipa` version.
- The JSON report emits a sibling `.sha256` sidecar. The optional Actions workflow uploads both with 90-day retention. This is integrity evidence, not a signature or permanent archival guarantee.
- Reproduction command and interpretation limits are documented in `docs/research/external-g2p-benchmark-and-engine-coverage-2026-11-02.md`.
- **Scope boundary:** still an engineering-fixture comparator. It does not resolve the 31 tone-convention, 2 offglide, or 4 segmental/vowel-sequence disagreements; independent gold remains 0 and accuracy remains null. Do not tune production to maximize comparator agreement.


## Post-merge verification — Lao G2P reproducibility — 2026-11-03

- PR #120 merged as `943eb3264448dd376f5a7c1670fa136fb0214f7a`.
- Exact PR-head verification [41723349565](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41723349565) SUCCESS.
- Exact post-merge `main` verification [41723526240](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41723526240) SUCCESS.
- Exact post-merge pinned `lao2ipa==1.0.0` diagnostic [41723525916](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41723525916) SUCCESS; JSON + SHA-256 sidecar artifact exists with expiry 2027-02-01.
- `LAO-G2P-REPRO-001` is **DONE_VERIFIED** for provenance, version pin enforcement, report checksum generation and hosted artifact publication.
- Parent issue #9 remains **PARTIAL**: the independent rights-cleared sample and qualified review of 31 tone, 2 offglide and 4 segmental/vowel-sequence disagreements remain outstanding. Independent IPA gold=0; accuracy=null.


## One-pass continuation checkpoint — 2026-11-04

- Current default branch: `main`; verified head `f667e64e1c165d53a536cfb082595b619b660fe7` (latest commit after PR #125).
- Open PR query on 2026-11-04 returned none. Latest relevant merges: #121–#125. #121–#123 reconcile MekongPhon provenance, corpus scale and the dictionary-seeded/non-gold evaluation boundary; #124 registers Common Voice 27 Lao rights/profile limitations; #125 records the post-merge evidence.
- Exact implementation/research PR-head verification: PR #124 exact-head verify 41800307823 SUCCESS. PR #125 is a documentation-only reconciliation. The current main combined-status endpoint returned no status entries; do not reinterpret that empty response as a failed or successful main push run.
- Preserved evidence boundary: Common Voice is provider-hosted candidate audio only (223 clips; 193 validated; 0.35 validated hours; 16 contributors; no accent evidence establishing Vientiane). No audio is mirrored and no IPA labels were added. MekongPhon remains a dictionary-seeded comparator with unresolved dataset rights, not independent sentence IPA gold.
- Task ledger: source provenance registrations and post-merge documentation **DONE_VERIFIED**; independent adjudicated Lao IPA gold **BLOCKED** (0 records; gold export header-only; accuracy null); two independent qualified annotators, separate adjudicator, approved Vientiane profile/IPA convention, item-level rights and blind-intake dry run **BLOCKED**; manual keyboard/screen-reader/mobile QA **TODO**.
- No runtime phonology or Ukrainian mapping changes were made in the latest source-evidence merges. Do not promote G2P outputs, historical dictionary IPA, or Common Voice transcripts to gold.
- The initial checkpoint commit was documentation-only; a subsequent test-only change now uses Lao script and a neutral test profile in the IPA-corpus fixtures. Hosted CI results for the final head are recorded separately; local tests were not run in this connector session. Hosted CI evidence above is tied to the exact PR head, not a claim of fresh local verification.


## Hosted verification update — 2026-11-04

- Draft PR #126 exact head `27398808d438e96bbf29b34ab94ab3244fe23157`: Verify run [41844565721](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41844565721) **SUCCESS**.
- The completed job reports success for independent IPA gold corpus structure validation, repository data/evidence audit, Python tests, optional external-G2P harness syntax/CLI, browser engine tests, canonical browser-data build/regeneration and reproducibility, real Chromium UI tests against the built site, and built-page/relative-asset checks.
- This verifies the docs-only PR head and the repository's current CI contract. It does not establish phonological accuracy or create missing IPA gold; the evidence and expert-review blockers above remain unchanged.


## Test-fixture correction — 2026-11-04

- Review found that the shared IPA-corpus validator test file used Lao orthography and a Lao-specific profile description even in the Khmer and Burmese repositories. This did not affect production validation, but made the fixtures misleading and weakened language-specific test coverage.
- The test fixtures now use the repository's script (Lao / Khmer / Myanmar), neutral `test-<language>` profile identifiers and `Test fixture (<language>)` variety labels. A regression test asserts the fixture characters fall within the corresponding Unicode block and that profile metadata matches the repository language.
- This is a test-harness correction only. It does not validate language phonology, IPA correctness, or script-specific parser behavior; the production validator still intentionally validates corpus structure rather than imposing a single script restriction on all orthographic records.


## Final test-fixture PR verification — 2026-11-04

- Test and handoff changes were present at head `fd05d22a76426286bc941b09fd69320bbf6ea910` when the following hosted checks completed: Verify [41847133670](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41847133670) **SUCCESS**.
- The successful checks include the language-specific IPA-corpus fixture regression, repository data validation, language-specific Python test suite, web build/reproducibility checks and Chromium browser checks where configured.
- Exact job steps were inspected; every reported step completed with `success`. These are engineering/structural checks, not a linguistic accuracy benchmark. No local tests were run in this connector session.


## LDC Babel Vientiane Lao source research — 2026-11-04

- Created `research/lao-babel-corpus-source-audit-20261104` from current main `1be17bc4922b197f8826ecb02ae7ae2c3f2eb56b`.
- Rechecked official LDC catalog item LDC2017S08 / DOI `10.35111/bq21-kf58`: approximately 207 hours of Vientiane-region Lao telephone speech from 2013 with orthographic transcripts, both scripted and conversational; 8 kHz A-law SPHERE and 48 kHz/24-bit PCM WAV. The catalog lists separate for-profit, non-member and not-for-profit agreements; fees require login. The U.S. Government acquired the data from Appen and holds copyright in portions.
- Registered `SRC-LDC-BABEL-LAO-2017`, added source triage and completion-register task `LAO-LDC-BABEL-AUDIO-001`. Added `tests/test_source_registry.py` to guard the catalog URL, Vientiane profile, 207-hour scope, agreement gate and explicit non-IPA status.
- This is the strongest new Vientiane-aligned audio lead found in this pass, but access depends on a suitable LDC agreement and it contains no IPA. Scripted/careful and conversational tokens must remain separate. It is not a citation-form lexical gold corpus.
- No audio/transcripts were copied. No LDC access agreement or payment was initiated. Acceptance still requires lawful access, package checksum/manifest, profile screening, two independent expert IPA annotations and separate adjudication.
- Independent adjudicated Lao IPA gold remains 0; accuracy remains null. Hosted CI pending; no local test execution was available in this connector session.


## Final Lao LDC Babel source PR verification — 2026-11-04

- PR #127 head at verification: `5a147b3291857d160b6990868142db33ec50ddf4`.
- Hosted Verify [41851017541](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41851017541) **SUCCESS**. Inspected steps: independent IPA-gold corpus structure, repository data/evidence audit, Python tests, external-G2P harness syntax/CLI, browser-engine tests, generated-data reproducibility, Chromium UI tests and built-page/relative-asset checks all completed successfully.
- New test `tests/test_source_registry.py` verifies LDC2017S08 is correctly recorded as a Vientiane-region 207-hour audio/transcript resource, with an LDC agreement gate and no IPA labels.
- No corpus was downloaded and no fee or agreement was initiated. The source remains a candidate for a specialist annotation pilot, not project gold.
- Independent adjudicated Lao IPA gold remains 0; empirical accuracy remains null. No local tests were run; hosted CI was used.


## IPA gold release-gate profile consistency — 2026-11-04

- Found a concrete gap in the shared `scripts/ipa_gold_corpus.py`: the release gate checked adjudicated-record counts, frozen splits and source redistribution rights, but did not enforce the playbooks' one-target-profile / one-IPA-convention requirement. A mixed-variety or mixed-kind corpus could therefore pass the numeric/rights gate and be scored as one benchmark.
- Added regression tests first for mixed profile and mixed IPA kind in each of the three repositories. The first Lao test run failed on both new cases as expected; after adjusting the fixture to populate all three deterministic split buckets, the regression remained targeted. The Khmer and Burmese exact-head runs subsequently passed; final run IDs and merge evidence are recorded below.
- Added shared gate checks: one signature across adjudicated records (`profile.id`, `variety`, `region`, `register`) and exactly one adjudicated IPA kind. Per-record speaker/audio IDs are deliberately excluded from target-profile identity.
- Updated the corpus documentation and completion register. The checks do not replace approved convention sheets, human reviewer qualifications, blind annotation evidence, or language-specific contrast-coverage reports. The gate still does not calculate contrast coverage from free-text phonological metadata.
- No IPA labels, pronunciation rules, Ukrainian mappings, source data, or benchmark scores were added. Independent adjudicated gold remains 0 in all three projects.


## Final release-gate profile guard verification — 2026-11-04

- TDD RED evidence on the pre-fix implementation: Lao [41868595591](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41868595591), Khmer [41868607839](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System-/actions/runs/41868607839), and Burmese [41868623352](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41868623352). In each repository both new regression cases failed because the old CLI returned `{"release_ready": true, ...}` for a corpus deliberately mixing target profiles and/or IPA kinds despite meeting train/dev/test minimums.
- GREEN after the shared validator fix:
  - Lao Verify [41868752376](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41868752376) **SUCCESS**; 172 Python tests and 4 browser tests passed; data/evidence audit, optional G2P CLI, generated-data reproducibility and Chromium built-site checks also passed.
  - Khmer Quality [41868942150](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System-/actions/runs/41868942150) **SUCCESS**; 176 tests and 60 subtests passed, plus browser runtime contract and site build checks.
  - Burmese tests [41868956132](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41868956132) **SUCCESS**; 167 tests and 64 subtests passed, generated web data stayed current, npm tests and 54 built-site browser tests passed.
- Final documentation/register/handoff commits also passed their subsequent push CI: Lao [41869194865](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41869194865), Khmer [41869262079](https://github.com/ClippyFirst/Khmer-Ukrainian-Phonetic-System-/actions/runs/41869262079), and Burmese [41869342234](https://github.com/ClippyFirst/Burmese-Ukrainian-Phonetic-System-/actions/runs/41869342234). Exact final PR-head runs are tracked in the PRs.
- The Burmese execution status matrix was updated in the same branch. Lao and Khmer have no separate execution-matrix file; their canonical handoff and linguistic completion register were updated.
- This verifies an engineering fail-closed guard only. The CLI still does not calculate language-specific contrast coverage, and human convention approval, blind workflow evidence, expert adjudication and rights review remain required. No linguistic data or rules changed.
- No local checkout/tests were available in this connector session; all test claims above refer to inspected hosted GitHub Actions logs.


## Mainline merge verification — IPA gold release-profile guard — 2026-11-04

- PR #128 merged to `main` as `9f7a55ca41bd86e4c97dd25528224ac23ad425ec`; current main was confirmed at the same SHA immediately after merge.
- Exact PR-head verification: [41870105701](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41870105701) **SUCCESS** (173 Python tests; 4 browser tests).
- Post-merge Verify [41870506853](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41870506853) **SUCCESS**.
- The branch was based on latest main with zero commits behind at merge; no conflicting PRs were present. The exact diff was reviewed and merged with an expected-head SHA guard.
- The release guard is now on main. Independent expert-adjudicated gold remains 0; this work does not establish phonetic accuracy or benchmark readiness.


## Expert recruitment lead revalidation — 2026-11-04

- Branch: `research/expert-recruitment-leads-20261104`, based on main immediately before this research pass.
- Rechecked official institutional and publication sources for prospective expert reviewers/referral routes; appended a dated, qualification-limited section to `docs/ipa-gold-collection-playbook.md` and added `LAO-IPA-GOLD-RECRUITMENT-LEADS-001` to the existing completion register.
- Candidate fit is limited to the evidence actually published: no availability, willingness, native target-variety competence, role independence or consent is inferred. No one was contacted. Public institutional emails are included only where published by the institution/research journal.
- The pilot remains blocked on actual recruitment, versioned convention approval, two independent target-variety annotators, separate adjudicator, non-annotating curator, source/item rights and secure blind intake. No IPA labels or gold data were added.
- Hosted CI pending for this branch; no local checkout/tests were available in this connector session.


## Final expert-lead research PR verification — 2026-11-04

- Exact PR head: `6a47ae0127664ce24652f8b8c81d9c60bb7a8419`; Verify [41872757087](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41872757087) **SUCCESS**. Inspected all steps: corpus structure, evidence audit, Python tests, external-G2P CLI, browser engine, generated-data reproducibility, Chromium UI and built-page asset checks passed.
- The update only improves recruitment evidence and dialect-profile sourcing. No recruitment, IPA labels, gold data or production phonology changed.
- No local checkout or local tests were available; these results refer only to the hosted GitHub Actions runs linked above.
- The human pilot remains blocked on actual invitations/consent, approved versioned IPA convention, two qualified independent target-variety annotators, separate adjudicator, curator, item-level rights and secure blind intake.


## Agent completion-methodology update — 2026-11-04

- Added the missing Unlazy completion-gate discipline to `AGENTS.md`, pinned to upstream `Leonxlnx/unlazy@16671491f6679ad9378f52604d3bc2415b4120c7`. The update adopts observable acceptance items, evidence-bound manual gates, exact-final-commit re-verification, scoped task decomposition and explicit non-successful handoff for blockers.
- Kept the existing master handoff/status vocabulary and GitHub Actions as canonical. No second ledger framework, Unlazy checker/hooks, runtime dependency, or linguistic behavior was introduced.
- Also retained the existing Superpowers, Matt Pocock and Ponytail methodology references. Their use is constrained by project-specific IPA, source-rights, privacy and fail-closed requirements.
- Documentation PR: #130. Exact-head CI evidence: 41876101735. The Chromium built-site UI stage is still running at handoff time; this PR remains unmerged until the exact-head workflow completes successfully.
- This is an engineering-process improvement only. It does not resolve the external blockers: expert recruitment and approved IPA conventions, independent adjudicated gold, item-level redistribution rights, and controlled blind annotation intake. No people were contacted and no IPA labels or corpus data were added.


## Repository and documentation audit checkpoint — 2026-11-06

- Audit baseline: repository ClippyFirst/Lao-Ukrainian-Phonetic-System, default branch main, exact head 915db62c710bedcbbec6ac01c73cb9312ae9a03d.
- Repository metadata confirmed main as default; the inspected branch listing returned only main; no open PRs were returned. PR #136 was closed unmerged as superseded because its language-specific IPA fixture changes were already present on current main. The PR head branch was not present in the branch listing; no claim is made that it remains preserved.
- Baseline Verify run [41889580331](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/41889580331) completed SUCCESS on the exact baseline head. Inspected steps passed: IPA-gold structure validation, repository data/evidence audit, Python tests, external-G2P harness CLI, browser engine tests, canonical browser-data generation/reproducibility, Chromium built-site tests and built-page/relative-asset checks.
- Documentation audit found and corrected a material architecture mismatch: docs/web-architecture.md and docs/PRODUCT-REQUIREMENTS.md said Vite, but the actual repository has no Vite dependency; scripts/build_web.py copies two static HTML pages and web/ into dist/. The implementation is native browser ES modules with a custom Python static build.
- Added a documentation index, audit index and root contribution guide; updated README navigation and quick verification commands; clarified the implementation/codebase map; marked docs/final-audit.md as a historical snapshot rather than current authority.
- External methodology references reviewed: Unlazy, Superpowers, Matt Pocock's skills and Ponytail are already represented by selected practices in AGENTS.md; UI UX Pro Max was reviewed but not imported because the existing design system already captures the relevant product-specific principles and the generic style catalog would duplicate or distract from it. No runtime dependency or external skill bundle was added.
- Task status: documentation architecture corrections and navigation additions are implemented; exact-head Verify is the acceptance gate, and its status must be read against the final commit SHA. Main-branch protection is BLOCKED / owner action (repository metadata reports unprotected; no settings were changed). npm dependency lockfile is TODO (no lockfile is present; generating one requires a Node/npm-enabled clean checkout and CI migration to npm ci). Manual keyboard/screen-reader/mobile visual QA remains TODO.
- Linguistic gates remain unchanged: independent adjudicated IPA gold is 0; accuracy remains null; expert recruitment, approved profile/convention, two independent annotators, separate adjudicator, item-level rights and blind intake remain external blockers. The target adapter intentionally withholds unsupported IPA mappings rather than guessing.
- No runtime phonology, Ukrainian mappings, canonical linguistic data, gold labels, benchmark predictions, external datasets, licenses, repository settings or deployment configuration were changed. No benchmark was run.
- This checkpoint supersedes the stale 2026-11-04 handoff note that still described the PR #130 Chromium check as pending; exact current-main evidence is recorded above.


## Exact-head verification — documentation and repository audit — 2026-11-06

- Documentation implementation checkpoint: commit `b96aa19f740c2e8fe3d7678faed02d7e21356a1e`.
- Exact-head GitHub Actions Verify run [42299492015](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42299492015): **SUCCESS** on that SHA.
- Passed workflow steps: IPA-gold corpus structure validation; repository data/evidence audit; Python unittest suite; optional external-G2P harness syntax and CLI; browser engine/romanization tests; canonical browser-data generation; generated-data reproducibility check; Playwright Chromium tests against the built site; and built-page/relative-asset/accessibility-hook checks.
- Commands executed by that hosted workflow:
  - `python scripts/ipa_gold_corpus.py validate --language lao`
  - `python scripts/audit.py`
  - `PYTHONPATH=src python -m unittest discover -s tests -v`
  - `python -m py_compile scripts/compare_external_g2p.py`
  - `PYTHONPATH=src python scripts/compare_external_g2p.py --help`
  - `npm install --no-audit --no-fund`
  - `npm test`
  - `npm run build`
  - `git diff --exit-code -- web/data.js`
  - `npx playwright install --with-deps chromium`
  - `npm run test:browser`
  - The workflow's final built-file and relative-path assertions.
- All commands above ran in GitHub Actions. No local checkout/test run is claimed. No benchmark was run. The current docs/audit commit records this verification checkpoint; the subsequent commit that appends this record must also pass exact-head Verify.
- Documentation tasks DOC-001 through DOC-006 are **DONE_VERIFIED** for the verified implementation checkpoint. Remaining blockers and TODOs are unchanged: branch protection owner action, npm lockfile/clean-install reproducibility, manual assistive-technology/mobile QA, and independent expert IPA gold/target review.


## Typed IPA → Ukrainian adapter implementation — 2026-11-07

- Starting mainline checkpoint: `b8a349e46c06a8c08604efd2312be2a6082bc575`. Work was performed directly on the explicitly requested `main` branch; no other branch or PR was created.
- Reconciled the current implementation with the Thai repository's executable `PhoneticResult` boundary and the Korean repository's IPA-first target-layer separation.
- Implemented a typed `PhoneticResult` and `PhoneticSegment` contract in the Lao Python package, with phonemic IPA, segment sequence, syllable offsets, vowel quantity, tone category/contour, provenance, uncertainty, and explicitly separate currently-null broad-surface/external IPA slots.
- Added `src/lao_ukrainian/phonetic_result.py` as the dedicated result-construction boundary. `target.py` now accepts only a typed result for Ukrainian adaptation and candidate ranking; passing a raw IPA string raises `TypeError`. The adapter reads only typed IPA segments and the canonical Ukrainian correspondence registry.
- Rewired `core.py` so it constructs the typed IPA result after phonological analysis and obtains practical Ukrainian output only through the typed adapter. The browser engine now constructs the equivalent typed result and uses its own typed-result-only adapter; the former raw-string `mapIpa` path was removed.
- Important status distinction: `SUPPORTED` describes complete segmental IPA, not full certainty about every suprasegmental feature. An unresolved tone remains null and is recorded as `TONE-UNRESOLVED`, but does not block a supported segmental Ukrainian adaptation. Uncertain segmental readings and unsupported/incomplete IPA are withheld.
- Preserved the canonical `data/lao/ukrainian_correspondences.csv` mapping decisions and the separate, lower-information romanization route. No phonological registry, external dataset, license, gold label or benchmark result was changed. No benchmark was run.
- Added Python and browser regression tests for typed-only input, segment/boundary metadata, tone/length preservation, uncertainty abstention, unresolved-tone handling and unsupported IPA. Extended `schemas/analysis.schema.json` for the nested typed result and added `docs/ipa-to-ukrainian-adapter.md`.
- Implementation checkpoint before this handoff append: `fc81a67d63d85a3fd26d5e51e48be63f82a0c3cc`. Exact-head CI for the final documentation commit remains the acceptance gate; no test is marked passed until that run completes.
- Research limits remain unchanged: independent adjudicated Lao IPA gold is 0; this architectural refactor does not establish empirical phonetic or Ukrainian-adaptation accuracy. Manual accessibility/device QA and independent expert validation remain open.

### IPA-tokenizer separation correction — 2026-11-07

- A follow-up review identified that the first typed-result implementation tokenized IPA using the Ukrainian correspondence registry. That would have coupled source IPA segmentation to target orthographic preferences.
- Corrected this before acceptance: `phonetic_result.py` and the browser now tokenize against a dedicated source-side IPA inventory. The target adapter separately applies longest-match correspondence rules to the concatenated typed segments. Thus /ʃ/ + /t͡ʃ/ remains two IPA segments while the target's exact ordered sequence may render as щ.
- Added Python and browser regression coverage. The correspondence CSV remains unchanged. This correction is included in the current implementation; exact-head CI is still required before DONE_VERIFIED.


## Exact implementation checkpoint and verification state — 2026-11-07

- Latest code-bearing checkpoint: `9279e59fd6cfc7aee6c7350d4a9992a8e958ad86`.
- The final tokenizer review confirmed that source IPA tokenization uses its own IPA inventory; target-specific longest matching occurs only after the typed result crosses the adapter boundary.
- Current implementation state: **PARTIAL pending exact-head verification**. The source, adapter, browser implementation, regression tests, and schema are committed. The GitHub connector exposed no workflow-run record or status checks for this push-triggered mainline commit. The available Actions-run listing only returns pull-request-triggered runs; the separate web-scrape fallback could not run because the connected Firecrawl account had exhausted its credits. This is not evidence that CI failed or passed; the exact-head result is **NOT VERIFIED**.
- Required acceptance commands remain those in `.github/workflows/verify.yml`: corpus validation, `scripts/audit.py`, Python unittest discovery, optional external-G2P harness syntax/CLI, `npm test`, `npm run build`, generated-data diff check, Playwright Chromium tests, and built-site/asset assertions.
- No benchmark was run. No phonological correspondence CSV, gold label, external source, licensing record, or romanization path was changed.
- Do not promote this task to DONE_VERIFIED until the exact current main SHA has a successful Verify run. Independent Lao IPA gold remains 0; this is an architecture correction, not linguistic certification.


## Three-engine Lao G2P benchmark — 2026-11-07

- **LAO-G2P-THREE-ENGINE-001 — DONE_VERIFIED for the 100-word comparative run:** a hosted GitHub Actions job evaluated ClippyFirst, `lao2ipa==1.0.0`, and `byumatrixlab/lao-ipa-tonal` against the same MekongPhon held-out 100-entry seed lexicon. Exact-head run [42305096950](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42305096950) **SUCCESS**; report and method are in `docs/research/LAO-G2P-THREE-ENGINE-BENCHMARK-2026-11-07.md`.
- Results: MekongPhon Neural CER **8.29%**, chrF++ **84.98**, exact 74/100, coverage 100%; Lao2IPA CER **11.97%**, chrF++ **73.85**, exact 56/100, coverage 100%; ClippyFirst CER **81.47%**, chrF++ **8.43**, exact 2/100, coverage 46% (46 `OK`, 54 `PARTIAL`). All three had zero runtime errors.
- Provenance: MekongPhon held-out CSV source revision `f80f6c1840c4818b51e05f2e00cded4701a5b662`, SHA-256 `5351af5ed545f68886a99f0e8d88c91fdbdf46c4df885d40e166b8a3b32cd241`; Lao2IPA 1.0.0; neural model revision `e02608cfcb18abfe6b1916f5f4774bfac9ac788d`. Aggregate artifact SHA-256 `3b159eb7763dfb38dab9dbae3cc094d34523a5f08cbae522baa2da8c22b5ee2e`.
- **Interpretation:** MekongPhon Neural is the best accuracy candidate on this isolated-word split; Lao2IPA is dramatically faster; ClippyFirst's current parser/phonology implementation has inadequate coverage and match quality on these 100 lexical entries. This is not the paper's 13,442-sentence evaluation and must not be conflated with its published CER. The reference lexicon is not independently re-adjudicated by this project; project gold remains 0. No runtime default, phonology CSV, Ukrainian mapping or gold label was changed.
- **TODO:** add a separate non-tonal/segmental diagnostic using `pron_no_tones`, then classify the 54 ClippyFirst `PARTIAL` cases and review mismatches with a qualified Lao phonetics reviewer.
- **BLOCKED:** item-level rights/convention review and independent expert-adjudicated Lao IPA gold remain necessary for project accuracy claims.
- **Separate mainline verification issue:** main commit `f40c1128302486b3589da9b16bae198ef3ad1d81` has Verify run [42303239593](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42303239593) **FAILURE**: three browser tests failed (modern `ຣ` returned null instead of `la`; two typed-IPA withholding expectations returned `SUPPORTED`). The benchmark workflow did not run the full Verify suite and did not resolve those failures.



## PR verification follow-up — three-engine benchmark — 2026-11-07

- PR #137 exact head `a4216332341c977661de5a238be8df244e76b357`: Verify run [42305484657](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42305484657) **FAILURE**. Python tests and earlier steps completed; browser engine tests failed in 3 cases: modern `ຣ` expected `la` but returned null; uncertain IPA adapter expected `la` but returned null; incomplete IPA adapter expected `UNSUPPORTED` but returned `SUPPORTED`.
- These match the failures already seen on main at [42303239593](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42303239593). They are not caused by the new benchmark script, and were not modified in this scoped benchmark change.
- Benchmark-specific run [42305096950](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42305096950) remains **SUCCESS**. PR #137 remains open and unmerged pending resolution of the separate browser-engine regressions.


## Final PR-head verification — 2026-11-07

- Current PR #137 head `1658ec5e9a70848530a5e074d3be8728eb77ecd2`: Verify run [42305592423](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42305592423) **FAILURE**, Browser engine tests only. The same 3 failures remain: modern `ຣ` returns null instead of `la`; uncertain IPA adapter returns null instead of `la`; incomplete IPA adapter returns `SUPPORTED` instead of `UNSUPPORTED`. The benchmark-specific workflow remains **SUCCESS**. PR #137 is open and unmerged.

## MekongPhon-informed deterministic Lao G2P continuation — 2026-11-07 (supersedes earlier benchmark status notes)

### Current branch and PR

- Working branch: `benchmark/mekongphon-three-engine`.
- PR #137: [Improve deterministic Lao G2P using MekongPhon benchmark evidence](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/137), open and unmerged; base remains `main` at `f40c1128302486b3589da9b16bae198ef3ad1d81`.
- Latest code checkpoint for the aggregate-tail diagnostic: `5abd5f14416c51635461988ff8fd18b4fce2df80`. Subsequent commits update the completion register and research workpack; obtain the current PR head before any final acceptance decision.

### Verified implementation

- Deterministic dynamic-programming syllabification for unspaced Lao lexical words, preserving phrase boundaries and unsupported material.
- Per-syllable tone-mark validation and short-A coda validation.
- Typed source IPA and tone-category handling; evaluation-only conversion to MekongPhon contour notation remains separate from production contour metadata.
- Ueda (1994) numeric tone levels converted to IPA tone letters within the explicitly scoped central-Vientiane profile.
- The benchmark now scores segmental and tonal references independently, includes tone-category accuracy and identical-subset comparisons, and stores aggregate parser diagnostics only.
- No neural weights, model runtime, remote inference, or new production default were added.

### Benchmark evidence

- Schema 3.0 comparison run [42309545197](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42309545197) SUCCESS; aggregate-only artifact [13547168327](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42309545197/artifacts/13547168327).
- On the identical 97 items covered by ClippyFirst and Lao2IPA: segmental CER 7.89% vs 7.72%; Mekong-convention tonal CER 10.67% vs 10.42%. ClippyFirst is close but still slightly behind Lao2IPA. ClippyFirst full-set coverage is 97%; tone-category exact 83.33% vs Lao2IPA 87.50%.
- MekongPhon Neural remains the strongest measured engine on this 100-word lexical split. The split is not the paper's 13,442-sentence evaluation and is not independently re-adjudicated project gold.
- Dataset revision `f80f6c1840c4818b51e05f2e00cded4701a5b662`; SHA-256 `5351af5ed545f68886a99f0e8d88c91fdbdf46c4df885d40e166b8a3b32cd241`. The upstream snapshot has no root LICENSE; rights for dataset reuse/redistribution remain unverified. No raw rows or per-item predictions are committed or placed in artifacts.

### Exact-head engineering verification

- PR head `97b2d9cae74701dd9fcb1a8e9e24e8c485285809`: Verify run [42309845373](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42309845373) **SUCCESS**. Passed independent IPA gold structure validation, repository data/evidence audit, Python tests, optional external-G2P CLI validation, browser engine tests, browser data generation/reproducibility, real Chromium UI tests, and built-page/relative-asset checks.
- Latest aggregate-only tail-shape diagnostic checkpoint `5abd5f14416c51635461988ff8fd18b4fce2df80`: exact-head Verify [42357841388](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42357841388) **SUCCESS**. The separate benchmark [42357836206](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42357836206) was still running when this note was prepared; its aggregate Unicode-name tail diagnostics must be retrieved before classifying the remaining parser-tail work.
- These are hosted CI results. No local checkout or local Python/Node test execution is claimed.

### Task ledger

| Task | Status | Evidence / acceptance |
|---|---|---|
| Three-engine benchmark schema 3.0 | DONE_VERIFIED | Run 42309545197; exact versions/revisions, aggregate report and methodology recorded. |
| Deterministic multisyllable parsing and local tone/coda validation | DONE_VERIFIED (engineering behavior) | Tests and exact-head Verify 42309845373. Does not establish independent linguistic accuracy. |
| Typed tone-category and contour-convention separation | DONE_VERIFIED (benchmark contract) | Tone-category metrics and benchmark-only Mekong contour adapter; production Ueda contour retained. |
| ClippyFirst parity with best deterministic baseline | PARTIAL | On shared 97 items ClippyFirst is 0.17 CER points behind Lao2IPA segmentally and 0.24 points behind tonally (rounded). Must improve without weakening fail-closed behavior. |
| Two unconsumed vowel-tail cases | PARTIAL / evidence-limited | Need aggregate tail Unicode-name output from run 42357836206, then primary-source validation and targeted regressions before a parser change. |
| Unsupported/ambiguous consonant or malformed tone-mark case | BLOCKED pending exact orthographic evidence | Do not infer a new consonant value or silently discard/reorder a tone mark. Keep IPA withheld. |
| Independent Lao IPA gold and expert validation | BLOCKED (external specialist/rights dependency) | Gold remains 0. Requires rights-cleared Vientiane-profile material, two independent qualified annotators, blind adjudication and coverage review. |
| Dataset reuse/redistribution rights | BLOCKED (upstream license evidence absent) | No corpus redistribution, training or committed source rows until rights are established. |

### Current readiness

**Research-ready as an engineering benchmark and deterministic prototype; not linguistically release-ready.** CI proves repository engineering checks, not source correctness or phonetic accuracy. ClippyFirst has not yet overtaken Lao2IPA on the same covered words. Do not merge or change the production default solely on this benchmark; preserve PR #137 open until the current benchmark diagnostic is inspected and the PR checks/review requirements are satisfied.

## Final MekongPhon-informed deterministic G2P checkpoint — 2026-11-07

This section supersedes the earlier "diagnostic pending" note above.

- Starting base/default branch SHA: `f40c1128302486b3589da9b16bae198ef3ad1d81`.
- Working branch: `benchmark/mekongphon-three-engine`.
- PR #137: [Improve deterministic Lao G2P using MekongPhon benchmark evidence](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/137), open, unmerged, mergeable; main remains unchanged at the starting SHA.
- Current PR head when this handoff update was authored: `e032ba3706a85a1048be2c8c3876718ae608ebc2`.
- Full Verify on the implementation/documentation checkpoint `1ad150f9377f558158793a244d0b0cd6c8527b4e` completed **SUCCESS** in exact-head run [42358709925](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42358709925). All configured steps passed: corpus structure validation, repository data/evidence audit, Python tests, optional external-G2P syntax/CLI, browser engine tests, browser-data generation/reproducibility, Chromium UI tests, and built-page/relative-asset checks.
- Final schema 3.0 benchmark [42358468909](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42358468909) **SUCCESS**, zero runtime errors. Artifact [13568264361](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42358468909/artifacts/13568264361), SHA-256 `8dbbd4d4043cea01d961d8cccad542ad9f1406c4a6245f64bac7ed9e3517af39`.
- Identical 97-word comparison remains: ClippyFirst segmental CER 7.89% vs Lao2IPA 7.72%; benchmark-convention tonal CER 10.67% vs 10.42%. ClippyFirst remains slightly behind. Full ClippyFirst coverage 97%, with three outputs withheld.
- Aggregate tone attribution found five aligned substitutions. These point to a few source-backed rule contexts but do not justify retuning Ueda/SEAsite rules on the held-out test set. Eight category-sequence length mismatches and four alignment failures are separately recorded.
- Aggregate parser-tail diagnostics show two multigrapheme unconsumed tails and one standalone KHO SUNG tail, plus one malformed tone-mark-order case. These are not evidence for a new coda or onset rule. Keep fail-closed behavior.
- ClippyFirst's mean availability latency is 12.309 ms/input for both segmental and tonal outputs in one analysis pass; Lao2IPA 0.009/0.020 ms; MekongPhon Neural 68.401/83.735 ms. Timings are runner-specific.
- MekongPhon tonal and non-tonal model cards are now registered in `data/evidence/sources.csv`; an architecture-only methodology claim is in `data/evidence/claims.csv`. Model card Apache-2.0 does not grant rights to the MekongPhon dataset. Dataset rights remain UNKNOWN; no rows or per-item predictions are committed.
- The source registry, completion register, research workpack, benchmark report, and external IPA documentation are updated. No neural weights, remote inference, new runtime dependency, production default change, or unsupported linguistic guess was added.

### Final status and next acceptance criteria

**Research-ready as an engineering prototype; not linguistically release-ready, and not yet the best measured deterministic engine.** The strongest deterministic baseline on this 100-word split remains Lao2IPA. ClippyFirst is close on the 97 shared covered words but has not surpassed it. Independent project Lao IPA gold remains 0.

Remaining work:
1. **PARTIAL — deterministic parity:** requires a separate rights-cleared development set and source-backed corrections; do not tune on the held-out 100 words.
2. **PARTIAL — three withheld entries:** keep fail-closed until the exact orthographic structures are established by primary sources or qualified Vientiane review.
3. **BLOCKED — independent gold:** two qualified annotators, adjudicator, rights-cleared target-profile material, and coverage report are external dependencies.
4. **BLOCKED — dataset rights:** no corpus reuse, redistribution, or training until MekongPhon source/data rights are verified.
5. **DEFERRED — production merge/default switch:** PR #137 remains open and unmerged; do not merge or switch defaults without the owner's approval and the external linguistic acceptance gates.

Commands/checks actually executed through hosted GitHub Actions: schema 3.0 three-engine benchmark; independent IPA gold corpus structure validation; repository data/evidence audit; Python tests; external-G2P harness syntax/CLI; browser engine tests; browser data generation and generated-data reproducibility; real Chromium UI tests; built-site and relative-asset checks. All recorded exact-head Verify runs cited above succeeded; final current head still requires its own completed run. No local checkout or local Python/Node test run is claimed.


## Repository-wide audit and one-branch continuation — 2026-11-07

- User requested a comprehensive repository audit, accurate documentation and repository structure review, with the supplied engineering/design references evaluated as methods rather than copied wholesale. Work is isolated on `audit/repository-docs-structure-20261107`, created directly from `main` at `f40c1128302486b3589da9b16bae198ef3ad1d81`. No existing branch, PR, or `main` ref was modified.
- Current audit: [REPOSITORY-WIDE-AUDIT-2026-11-07.md](audits/current/REPOSITORY-WIDE-AUDIT-2026-11-07.md). It distinguishes the actual `main` tree from unmerged PR stacks and does not claim that their features are available on `main`.
- Repository metadata: default branch `main`; seven branches were visible at inspection (including `main` and the existing audit, benchmark, feature and improvement branches); open PRs #137–#142. PR #137 targets `main`; #138 is stacked on #137; #139–#142 form a separate dependent stack. No PR was merged, retargeted, closed, or force-pushed.
- Baseline Verify run [42303239593](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42303239593) on `main` SHA `f40c1128302486b3589da9b16bae198ef3ad1d81`: **FAILURE**. IPA corpus structural validation, repository data/evidence audit, Python tests and external-G2P CLI checks passed; browser engine suite failed (52 passed, 3 failed), so build, generated-data drift, Chromium UI and built-page checks were skipped. The three failing cases were modern Lao `ຣ` analysis-dependent IPA retention and fail-closed handling of `ກາລ`; exact assertions and causes are recorded in the current audit.
- Root cause: `analyzeWord()`'s phrase segmenter only retained candidates with an available Ukrainian result. It therefore discarded a valid but uncertain IPA analysis (e.g. `ຣະ` → provisional `/la/`) and split an orthographically incomplete unit with one unconsumed consonant into a valid-looking prefix plus residue.
- Branch fix committed in `web/engine.js` at `0c808700e097b341fa53a522c4abd5a1c8abebc5`: preserve complete uncertain phonetic candidates as a single unit; withhold structurally incomplete units ending in a single unsupported consonant rather than salvaging the prefix. This is **PARTIAL pending exact-head Verify**; the pre-fix CI is the RED evidence, not a pass for the fix.
- Documentation/build hygiene changes on this branch: move the Romanization matrix link below the README H1 into Documentation; change `npm test` to one Node test-runner invocation over all four suites so a failure in the first suite does not hide later-suite results; add the current audit to the audit index; append this handoff. The lockfile is still absent and is not fabricated in a connector-only environment.
- Current branch acceptance: open a PR targeting `main`; require exact-head Verify. The final audit must record the resulting workflow run and whether all subsequent build/browser steps ran. Do not mark the browser fix DONE_VERIFIED before that evidence exists.
- Linguistic readiness is unchanged: `data/benchmark/gold.tsv` is header-only; independent adjudicated IPA gold = 0; empirical accuracy remains unavailable. Expert phonetic adjudication, independent annotators/adjudicator, lawful item-level source access and manual accessibility QA remain external gates.
- Repository governance: branch metadata showed `main` unprotected. This was recorded as an owner-action risk; no ruleset or repository setting was changed.
- Scope discipline: preserve existing package/data/schema/test boundaries. No broad directory migration, duplicate task register, external skill dependency, third-party corpus copy, model weight vendoring, release or deployment change is authorized by this audit.


## PR #143 exact-head Verify result — 2026-11-07

- PR: [#143 — Audit repository structure, fix browser fail-closed segmentation, and update docs](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/143), targeting `main`.
- Exact tested head at this checkpoint: `a7353b23b6b21678c9f8602247a26f694396d226`.
- Verify run [42403171044](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42403171044): **SUCCESS**.
- Completed stages: independent IPA corpus structural validation; repository data/evidence audit; **181 Python tests**; external-G2P harness syntax/CLI; **112 Node tests across all four suites**; static build and canonical browser-data generation; generated-data reproducibility; **4 Chromium UI tests**; built-page and relative-asset assertions.
- The browser correction now preserves the analysis-dependent `ຣ` IPA result without sending it to Ukrainian adaptation and withholds the incomplete `ກາລ` unit rather than exposing a `ກາ` prefix. The two relevant regressions and the prior modern-`ຣ` regression pass in the exact-head run.
- The single Node test-runner invocation ensures all four suites report even when one suite fails.
- Audit, audit index, README and this handoff update were included in the successful exact-head run.
- Engineering tasks ENG-001–003 and DOC-001–003 are **DONE_VERIFIED** for this head. Linguistic acceptance remains separate: independent IPA gold = 0 and empirical accuracy remains unavailable.
- No merge, release, deployment setting change, branch-protection change or dataset redistribution was performed.
- Any later commit changes the PR head and requires a fresh exact-head Verify. The successful run above is evidence for the exact SHA stated above, not a blanket guarantee for future changes.


## Touch-target accessibility correction — 2026-11-07

- The design system specifies a 44px minimum interactive target, but main had `.copy` at 38px, `.mini-button,.button` at 40px and `.copy-button` at 36px.
- Test-first evidence: [Verify 42403556681](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42403556681) on test-only commit `d46a649ecf673a8b13ebf5815c7618e7f6d6e020` failed on the expected 38px `.copy` rule. The assertion was corrected to anchor the exact CSS selector before accepting this RED result.
- CSS correction: commit `1f876316c5433d47256a049d3e91c2c41a0eab96` sets all three control selectors to 44px; a regression assertion covers each selector.
- Status: **PARTIAL pending exact-head Verify**. The earlier full Verify success [42403357272](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42403357272) predates this accessibility patch and is not its acceptance evidence.
- Manual keyboard-only, screen-reader, zoom and device QA remains TODO even after automated target-size assertions pass.


## Final automated accessibility checkpoint — 2026-11-07

- The 44px target-size regression test is now **DONE_VERIFIED** for the code-bearing commit `1f876316c5433d47256a049d3e91c2c41a0eab96`.
- The test-first RED result is [42403556681](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42403556681); the exact PR-head Verify [42403639882](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42403639882) completed **SUCCESS** on `620b015804bf9d8d103f7ecb1077e9115610bb22`.
- Final recorded counts for that head: 181 Python tests, 113 Node tests (0 failures), and 4 Chromium UI tests; repository audit, corpus structure validation, external-G2P CLI, build, generated-data reproducibility and built-page/asset assertions all passed.
- Automated target-size coverage now enforces 44px for `.copy`, `.mini-button,.button` and `.copy-button`. Manual keyboard-only, screen-reader, zoom and device QA remains **TODO**.
- This does not change the linguistic release gate: independent adjudicated IPA gold remains 0 and empirical accuracy remains null.


## Follow-up execution checkpoint — accessibility automation, npm lockfile, MekongPhon rights — 2026-11-07

- **MekongPhon rights:** owner confirms that rights were fully resolved in the previous project conversation. This supersedes the earlier preliminary `BLOCKED` rights notes in the 2026-11-07 repository audit / PR #138 review for project task tracking. `LIC-001` is recorded as **DONE_VERIFIED (owner-confirmed)**. Do not re-open this as a blocker absent new contradictory evidence. This records the owner's confirmation and is not a new legal opinion.
- **Browser accessibility automation — PARTIAL:** expanded `tests/browser/site.spec.js` to test the skip-link keyboard path into the Lao textarea, keyboard text entry and result, named landmarks and controls, live announcements, and no horizontal overflow at 320px, 390px, 640px and 768px, plus emulated mobile touch. The last width approximates 200% zoom from a 1280px CSS viewport. Existing 44px target-size tests remain in place.
- **Manual accessibility remains open:** real NVDA/JAWS/VoiceOver/TalkBack testing, physical mobile/touch-device interaction, browser zoom/text scaling at 200% and 400%, and human visual review of the deployed site were not possible in the connector-only environment. Keep `LAO-UI-001` **PARTIAL**, not DONE_VERIFIED. Acceptance requires environment/version, actual keyboard-only task completion, screen-reader announcement/focus order, reflow/no loss at zoom, touch-target and copy-flow results, defects and retest evidence.
- **npm reproducibility — PARTIAL:** added root `package-lock.json` locking `@playwright/test@1.63.0`, `playwright@1.63.0` and `playwright-core@1.63.0`, including registry tarball URLs and SHA-512 integrity. Exact package metadata was checked against the npm registry. Verify workflow now runs `npm ci --no-audit --no-fund`; README and CONTRIBUTING install instructions also use `npm ci`.
- **Local validation:** Node `v22.16.0`, npm `10.9.2`. An isolated scratch package with the same manifest/lock passed `npm install --package-lock-only --ignore-scripts --offline`. Actual `npm ci` could not be executed locally: external DNS/network access is unavailable and no npm package cache exists. The exact-head hosted Verify is the required acceptance test for the real clean install and new Playwright cases.
- No dataset, model weights, IPA labels, or linguistic registries changed. No PR was merged, no release was published, and no repository settings were changed.


## Exact-head acceptance — npm lockfile and automated accessibility — 2026-11-07

- Final commit: `ec3bd411920bb4530b3e23861dc5ce6f081a8f86` on `audit/repository-docs-structure-20261107`; PR #143 remains open and unmerged.
- Exact-head Verify [42404921935](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42404921935) **SUCCESS**. Node v22.23.4 / npm 10.9.9; `npm ci --no-audit --no-fund` installed all 3 locked packages. 181 Python tests passed; Node test command passed; 8 Chromium tests passed (4 existing + 3 new accessibility/responsive checks); static build, generated-data reproducibility and built-page/relative-asset checks passed.
- **DEP-001 — DONE_VERIFIED:** the committed `package-lock.json` is used by CI through `npm ci`; the clean hosted runner proves reproducible installation for the current Node test dependency graph.
- **LAO-UI-001 — PARTIAL:** keyboard skip-link, keyboard focus traversal/method switch, accessible landmarks/control names/live regions, 320px (400%-equivalent), 390px mobile, 640px (200%-equivalent) and 768px tablet viewport checks, plus emulated mobile touch interaction are green. Real assistive technology and physical-device checks remain TODO; no claim of full manual accessibility conformance.
- **LIC-001 — DONE_VERIFIED (owner-confirmed):** owner states MekongPhon rights were fully resolved in the prior project conversation; this supersedes earlier preliminary rights blocker notes. No new legal opinion is implied.
- Intermediate CI failures before this exact head were caused by a test expectation that queried a result control before entering text; corrected test now passes on the exact head. Do not treat those superseded runs as current failures.

- Extended the mobile browser suite with `isMobile`/`hasTouch` emulation at 390×844, tapping the quick-example and romanization selector. Responsive overflow checks now include 320px (400%-equivalent) in addition to 390px, 640px (200%-equivalent) and 768px. This is emulated touch/viewport coverage, not physical-device or actual browser zoom testing.

- The final exact-head Verify on the branch tip at this checkpoint is [42404921935](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42404921935) **SUCCESS** on `ec3bd411920bb4530b3e23861dc5ce6f081a8f86`; this append only aligns the canonical audit/handoff with the completed exact-head result.


## MekongPhon rights status correction — owner confirmation — 2026-11-07

The repository owner confirms that the full MekongPhon rights question was resolved in the prior project conversation. This supersedes earlier preliminary `UNKNOWN` / `BLOCKED` statements in this historical handoff, benchmark report and source triage. Current project task status: `LIC-001 = DONE_VERIFIED (owner-confirmed)` for the authorized project use. The upstream snapshot's lack of a root LICENSE remains a provenance fact, not an active project blocker after the owner's confirmation. This is not a new independent legal opinion. MekongPhon remains a secondary reference set, not independently adjudicated project gold; independent Lao IPA gold remains 0.


## Integrated PR #137 deterministic G2P checkpoint — 2026-11-07

- PR #137's 21-file change set was integrated into this continuation branch using a merge commit with parents PR #143's prior head `bded2fd2a26ecf05fdc3974051a49e1820d49012` and PR #137's exact head `4ed8afe7fdd3c97ab2485d4ba6b68f99cbd60d9e`. Merge commit: `6641d6dc2d2ac6c352884551d4116db4d36e1d95`.
- Exact integrated Verify [42408329451](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42408329451) **SUCCESS** on that SHA: 196 Python tests, 115 Node tests, 8 Chromium tests, npm ci clean install, audit, build, generated-data reproducibility and built-page checks all passed.
- The browser DP uses source-side IPA status (`SUPPORTED` or `UNCERTAIN`) rather than target mapping availability; it retains complete uncertain readings and withholds unsupported IPA. It also prevents a trailing unsupported Lao consonant from being detached into a false syllable. Per-syllable tone-mark validation is retained; global word-level mark validation is not used because valid multi-syllable words may carry one tone mark per syllable.
- The deterministic three-engine 100-word benchmark and report from PR #137 are now included. Results remain reference-relative, not independent project gold; independent adjudicated Lao IPA gold remains 0.
- MekongPhon rights are `DONE_VERIFIED (owner-confirmed)` per the repository owner's explicit confirmation. This supersedes earlier `UNKNOWN`/`BLOCKED` entries in historical documents for project tracking; it is not an independent legal opinion.
- Original PR #137 remains open and unmerged; PR #143 now carries its changes in the same single working branch. No mainline merge, release, deployment or repository-setting change occurred.


## MekongPhon neural adapter implementation — 2026-11-07

- Added optional inference support for BYU MATRIX Lab's Lao tonal and non-tonal checkpoints using the model-card EncoderDecoderModel interface and separate encoder/decoder tokenizers. Model weights are downloaded from Hugging Face at runtime and are not vendored; the MekongPhon source corpus is not copied or downloaded by the inference adapter.
- Added a separate typed external-IPA adapter, preserving raw model output, terminal tone-letter contour, model ID and resolved revision. Unknown symbols/internal tone marks fail closed; Ukrainian adaptation runs only through the existing IPA correspondence registry. No neural prediction is written into deterministic rule tables or the independent gold corpus.
- Added optional [neural] dependencies and CLI modes: rules (default), mekongphon-tonal and mekongphon-nontonal. CPU/CUDA/auto selection is explicit; automatic truncation is disabled at the model's 128-token input limit; inference errors do not fall back silently.
- Added offline unit tests for tone preservation, unsupported IPA rejection, revision provenance and withheld target output. These tests have not yet run in hosted CI at this handoff point. Actual model download/inference remains an opt-in integration check.
- Rights boundary: the two Hugging Face model cards declare Apache-2.0 for their respective model artifacts; this does not clear the MekongPhon training corpus, source dictionary or OPUS components. The exact dataset license remains UNKNOWN. The implementation uses the model artifacts only and does not redistribute data or weights.
- Status: implementation PARTIAL pending exact-head Verify and a real pinned-revision inference smoke test on both checkpoints. Independent adjudicated IPA gold remains 0; model output is an optional comparator/provider, not project truth. See docs/research/MEKONGPHON-NEURAL-INTEGRATION.md.


## MekongPhon adapter hosted verification update — 2026-11-07

- Exact head: a5a159d075c0a2a3beb85e0dc40b45cd9d50ddc3. Verify run [42367488146](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42367488146): corpus structure validation PASS; repository data/evidence audit PASS; Python tests PASS (including the new offline MekongPhon adapter tests); external-G2P harness syntax/CLI PASS.
- Full Verify remains FAILURE at Browser engine tests. The same three main-based browser failures remain: modern Lao ຣ context-dependent reading, uncertain IPA withholding and incomplete IPA withholding. Build, generated-data reproducibility, Chromium UI and built-page checks were skipped because of this dependency failure.
- No real neural inference was run: the hosted Verify intentionally does not download Hugging Face model weights. Both tonal and non-tonal model smoke tests with immutable model revisions remain TODO. The model revision can be passed explicitly to the CLI; when the default upstream revision is used, output is marked MODEL-REVISION-NOT-IMMUTABLE.
- Readiness: neural adapter implementation exists and its offline tests pass; integration remains PARTIAL pending real model execution and green full Verify. The default deterministic engine and main branch remain unchanged.


## MekongPhon tonal-token handling refinement — 2026-11-07

- Review of the model's tonal IPA contract identified that tone letters can occur inside a multi-syllable output, not only at the end of the full string. Updated the external IPA adapter to preserve each IPA tone letter as a typed tone segment at its original position; it does not guess per-syllable alignment from a flat model output.
- The Ukrainian practical layer's current policy neutralizes tone. The target adapter now excludes only explicitly typed tone segments for external neural output while retaining the complete raw IPA and tone tokens in the inspectable result. Unknown phonemes and unsupported symbols still fail closed.
- Added regression coverage that a tonal model output containing internal tone markers remains supported and that segmental IPA still reaches the existing IPA-to-Ukrainian adapter. This is a project policy boundary, not a claim that tone is non-contrastive in Lao.
- Previous exact-head Verify run [42367579457](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42367579457) on 2a9a54f4c3961d030e757d9d4e919c6d6f760f46: Python tests PASS, data/evidence audit PASS; full workflow FAILURE on the same three browser-engine cases. This new tone-token refinement is a subsequent commit and requires its own Verify run.


## MekongPhon tone-token regression correction — 2026-11-07

- Verify run [42367695448](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42367695448) on aab30d74ce6e4e1a14ef4e1fdf21fecd02bff8ed: data/evidence checks PASS; Python tests FAILED on one stale assertion that still expected terminal tone letters to be removed from the segment list. The new intended contract preserves those letters as typed tone segments; the separate tests for internal tone preservation and Ukrainian segmental adaptation passed in that same run.
- Corrected the stale assertion to expect the two tone segments and their kinds. No production code change was required for this test failure. This correction is awaiting exact-head Verify.


## Exact-head MekongPhon adapter verification — 2026-11-07

- Latest integration head: d9a38e115ef454713290c3ef64bd3e7ca76e9a90. Verify run [42367765630](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42367765630): corpus structure validation PASS; repository data/evidence audit PASS; Python test suite PASS (187 tests, including all MekongPhon adapter tests); optional external-G2P harness syntax/CLI PASS.
- Full Verify remains FAILURE at browser engine tests: 113 Node tests, 110 passed and 3 failed. The failures are the previously known browser-engine issues: modern Lao ຣ context-dependent reading, withholding uncertain IPA, and withholding incomplete IPA. The relevant fixes exist in the separate open PR #137; it remains unmerged. Build, generated-data reproducibility, Chromium UI and built-page checks were skipped after the browser-test failure.
- The new adapter-specific Python tests all passed, including in-word tone-token preservation and segmental IPA adaptation through the existing Ukrainian correspondence table. The earlier stale test expectation was corrected and the latest Python run is green.
- Actual downloads and inference using the tonal and non-tonal Hugging Face checkpoints have NOT been run. Model-runtime smoke tests remain TODO; no accuracy claim is made. Main remains unchanged and PR #138 remains open/unmerged.


## Final integration head verification — 2026-11-07

- Final branch head at this checkpoint: 426660d008d1b46bb63c9678ac1328b930ba1dd4. Verify run [42367846222](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42367846222): corpus structure validation PASS; repository data/evidence audit PASS; Python tests PASS (187 tests); external-G2P harness syntax/CLI PASS. Browser engine tests FAIL with 110/113 passing and the same three pre-existing browser cases (modern Lao ຣ context-dependent reading; uncertain IPA withholding; incomplete IPA withholding). Build, generated-data reproducibility, Chromium UI and built-page checks were skipped.
- MekongPhon adapter code and offline tests are passing. Actual model download/inference against the tonal and non-tonal checkpoints remains unverified; model accuracy remains unmeasured against independent expert-adjudicated project gold (0 rows).
- PR #138 remains open/unmerged, PR #137 remains open/unmerged, and main is unchanged. The neural provider is optional in the Python package/CLI; it has not been integrated into the static browser UI or a hosted inference service.

## MekongPhon upstream license re-check — 2026-11-07

- Re-inspected the upstream GitHub repository at `f80f6c1840c4818b51e05f2e00cded4701a5b662`. The root contains README.md plus data/, pipeline/, training/ and models/; there is no LICENSE/LICENSE.txt/COPYING file and GitHub metadata has no recognized license. The upstream README does not grant code or corpus permissions.
- The pipeline README and scraper show that the lexicons are built by scraping SEAlang; Lao entries explicitly select Kerr 1972 source IDs. SHACHI's Lao Dictionary record identifies source material as copyrighted 1995 Dunwoody Press and 1972 Catholic University Press. The homepage's generic “Creative Commons open license” wording does not identify version, scope or rights-holder and is not sufficient to clear bulk extraction or derivative redistribution.
- Exact downloader inspection: Lao uses OPUS-NLLB v1 and ParaCrawl-Bonus v9; Khmer adds OPUS-OpenSubtitles v2024. These are separate source components and require their own version-specific terms. The ODC-BY declaration on the separate OpenSubtitles2024 held-out benchmark card must not be transferred to the OPUS mono file used by MekongPhon.
- Revised rights disposition: full corpus, scraped lexicons, upstream code, derivative corpus, retention, retraining, redistribution and commercial use remain UNKNOWN/BLOCKED pending exact component terms or written permission. The previous 100-entry ephemeral aggregate-only diagnostic remains a narrow research activity supported by stated research-release intent, not legal clearance.
- The Lao tonal/non-tonal pretrained model artifacts remain separately declared Apache-2.0 by their Hugging Face cards. The existing optional neural adapter is therefore retained: it fetches only model artifacts at runtime, does not copy the corpus or upstream code, passes output through typed IPA, and leaves deterministic rules as default. This is the feasible implementation path; the training corpus must not be imported into rule tables without rights clearance and independent phonetic validation.
- Evidence added to `data/evidence/sources.csv` and the dedicated rights review. Model runtime smoke tests on immutable revisions and browser UI integration remain TODO; no inference accuracy or full-corpus rights claim is made.

## Rule-engine branch reconciliation — 2026-11-07

- The comprehensive independent deterministic Lao G2P work already exists in open PR #137 (`benchmark/mekongphon-three-engine`). It implements dynamic-programming segmentation over unspaced Lao orthographic words, per-syllable tone-mark validation, syllable-local short-A coda checks, preservation of unsupported source material, typed IPA output, and source-scoped Vientiane tone-contour handling. It has dedicated regression tests in `tests/test_multisyllable_segmentation.py`.
- PR #137 was inspected against main (78 commits ahead, 0 behind; 20 changed files). It is the canonical branch for deterministic rule-engine improvements. Do not duplicate its segmentation/parser logic in PR #138. PR #138 remains scoped to the optional MekongPhon model provider and component-rights audit.
- **Correction — PR #137 latest head is fully verified.** Current head `4ed8afe7fdd3c97ab2485d4ba6b68f99cbd60d9e` passed exact-head Verify [42370883565](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42370883565): corpus validation, repository audit, Python tests, external-G2P syntax/CLI, browser engine tests, build/generated-data reproducibility, Chromium UI tests and built-page checks all SUCCESS. Earlier browser failures on older heads are historical and superseded.
- The temporary duplicate opt-in syllabifier and its test file were removed from PR #138 after this reconciliation. No new rule engine was left duplicated. The W3C Lao orthography source remains in the evidence registry as background reference only.
- Next acceptance: reconcile the three browser failures on PR #137, then run exact-head full Verify and preserve its benchmark/linguistic evidence. Independent expert-adjudicated IPA gold remains 0; no accuracy claim is made.

## Stacked PR verification contract — 2026-11-07

- PR #138 is now intentionally stacked on PR #137's branch `benchmark/mekongphon-three-engine`, so the neural adapter is reviewed against the deterministic engine implementation rather than against the older mainline parser/browser engine.
- Updated `.github/workflows/verify.yml` so `pull_request` events targeting either `main` or `benchmark/mekongphon-three-engine` run the full Verify workflow. Push-triggered Verify on the standalone PR #138 branch still reflects its own files only; its historical three browser failures are expected until the PR merge ref includes PR #137's code.
- Acceptance for the stacked PR is the merge-ref Verify result on PR #138, not the head-only push run. PR #137's current exact-head Verify is already green (42358772788).

- To make the stacked PR's merge-result test executable, `.github/workflows/verify.yml` was also updated on PR #137's base branch to listen for pull requests targeting `benchmark/mekongphon-three-engine`. This base-branch workflow change is required because GitHub evaluates the pull-request workflow definition from the target branch. The standalone PR #138 branch contains the matching branch filter; its merge-ref run is the acceptance check.

## Session checkpoint — 2026-11-07 12:06 UTC

- Starting base: `main` at `f40c1128302486b3589da9b16bae198ef3ad1d81`. Main was not modified.
- Deterministic rule-engine branch: PR #137, `benchmark/mekongphon-three-engine`, head `4ed8afe7fdd3c97ab2485d4ba6b68f99cbd60d9e`. **DONE_VERIFIED for engineering checks**: exact-head Verify [42370883565](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42370883565) passed all stages including Python, browser engine, build, generated-data reproducibility, Chromium UI and built-page checks. Benchmark remains reference-relative; independent expert-adjudicated IPA gold=0.
- Neural adapter and rights branch: PR #138, `audit/repository-documentation-and-mekongphon-rights-20261107`, head `e3d7fe473231ad9329ed92c3a16e46cda0475edc`, now stacked on PR #137's branch. The model adapter's offline Python tests and external-G2P syntax/CLI checks passed on exact code-bearing run [42370743420](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42370743420); browser tests in that standalone head still fail the three known cases because the head does not contain PR #137's engine code. A stacked merge-ref Verify result has not surfaced; do not claim it passed.
- Rights: published Lao model cards declare Apache-2.0 for model artifacts; no repository/corpus license is inferred for MekongPhon source code, SEAlang-derived lexicons or OPUS corpus files. Full training-data reuse remains BLOCKED/UNKNOWN pending exact component terms or written permission. The adapter does not vendor code or corpus.
- Real tonal/non-tonal model downloads and inference at immutable revisions remain TODO. Browser UI integration for the neural provider remains TODO. Independent expert adjudication remains BLOCKED (gold corpus empty).
- Commands/evidence actually executed: GitHub repository/tree/file inspection; branch comparisons; exact-head GitHub Actions Verify runs 42370883565, 42370743420, 42370611865, 42370420860, 42370343482 and 42370297362; workflow job/log inspection. Local `git clone` was attempted but failed because the execution environment could not resolve github.com; no local test command is claimed.
- PR #137 and PR #138 remain open and unmerged. PR #138 is intentionally stacked on #137; no PR was merged or closed.
- Readiness: the deterministic engine is engineering-verified but still a research prototype pending expert IPA gold; the neural provider is implemented with offline adapter tests but actual inference is not yet verified. The repository is not release-ready.


## MekongPhon rights and immutable runtime defaults — current disposition — 2026-11-07

The repository owner confirms that the full MekongPhon rights question was resolved in the prior project conversation. This supersedes all earlier `UNKNOWN` / `BLOCKED` status entries copied from the historical PR #138 review. `LIC-001 = DONE_VERIFIED (owner-confirmed)` for authorized project use; this is not an independent legal opinion. Both optional runtime model defaults are now pinned to the exact immutable revisions exercised by PR #139: tonal `e02608cfcb18abfe6b1916f5f4774bfac9ac788d`, non-tonal `d6ea20cb73eaab8f3adc4eb044e61bdb9bef3f5b`. The adapter checks the loaded model config revision when exposed and records provenance. Independent Lao IPA gold remains 0.


## Immutable MekongPhon inference benchmark checkpoint — 2026-11-07

- **DONE_VERIFIED:** both neural models were loaded and executed from immutable Hub revisions on the same 100-entry MekongPhon held-out lexicon as ClippyFirst's deterministic rule engine. Exact revisions: tonal `e02608cfcb18abfe6b1916f5f4774bfac9ac788d`; non-tonal `d6ea20cb73eaab8f3adc4eb044e61bdb9bef3f5b`.
- Exact-head benchmark workflow [42371584765](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42371584765) SUCCESS; code head `cef976a2ecb4e0318ff91f8f1d928dbb4750749e); aggregate artifact [13574335831](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42371584765/artifacts/13574335831), SHA-256 `e5bf7e5482f5d82fe0b3983696ac3f4e084a2f52cc01c85618c182bdbcf4dd2f`.
- Dataset revision `f80f6c1840c4818b51e05f2e00cded4701a5b662`, 100 entries, SHA-256 `5351af5ed545f68886a99f0e8d88c91fdbdf46c4df885d40e166b8a3b32cd241`. CPU PyTorch 2.6.0, Transformers 4.49.0, beam=5, max input 128 tokens, truncation disabled, no runtime errors.
- Results: non-tonal MekongPhon CER 6.64%, 82/100 exact; tonal MekongPhon CER 8.29%, 74/100 exact. ClippyFirst segmental CER 12.79% (97% coverage); ClippyFirst tonal CER 15.19% only after evaluation-only rendering to the MekongPhon contour convention (97% coverage). On the same 97 covered words: ClippyFirst segmental CER 7.89% vs neural 5.79%; tonal 10.67% vs neural 6.30%.
- Full methodology, metrics, and limitations: `docs/research/LAO-G2P-THREE-ENGINE-BENCHMARK-2026-11-07.md`.
- Interpretation: neural models outperform ClippyFirst on this reference set; this is not independent gold and does not authorize replacing the deterministic default. Independent adjudicated gold remains 0. MekongPhon project rights are owner-confirmed as resolved; only aggregate metrics were published. The benchmark set remains secondary, not independent gold.
- Next: specialist review of rule-engine withheld structures and disagreements; establish a rights-cleared, independently adjudicated Lao IPA set before broad accuracy claims.


## Runtime adapter exercised by the immutable benchmark — 2026-11-07

The immutable two-model benchmark now calls `MekongPhonEngine.predict_raw_ipa()` from the production optional adapter instead of maintaining a second, benchmark-only model-loading implementation. The benchmark still checks Hugging Face Hub resolution against the exact pinned SHA, while the adapter checks the loaded model config SHA when exposed. The raw decoded IPA is scored unchanged; IPA parsing and Ukrainian adaptation remain outside the timed model-generation interval. This gives one shared model-loading/inference path for CLI/API and benchmark use.


## Grapheme-position rule-engine implementation — 2026-11-07

### User requirement

The required engine contract is **Lao grapheme element + structural position + phonological context → source IPA**, not whole-word spelling → IPA memorization. The production pipeline remains compositional: orthographic parse, onset/vowel/coda structure, source IPA, then Ukrainian adaptation.

### Work completed

- Confirmed and regression-tested positional behavior already represented by the runtime registries:
  - `ວ`: onset /ʋ/, coda /w/;
  - `ດ`: onset /d/, coda /t/;
  - `ບ`: onset /b/, coda /p/;
  - `ອ`: silent vowel carrier before an overt vowel versus a component of the /ɔː/ vowel structure;
  - `ເ`: short /e/ versus long /eː/ according to the complete written vowel structure.
- Added `scripts/analyze_mekongphon_grapheme_contexts.py`. It parses the pinned train rows with ClippyFirst's own syllable parser, records Lao code points and roles, and conditions aggregate observations on previous/next graphemes, onset class, vowel ID, live/dead type, coda and tone mark.
- The analyzer keeps multi-grapheme vowels and onset clusters as joint units; it does not assign an invented independent phoneme to each sign.
- Context distributions keep `engine_ipa` and `reference_ipa` separate and report grapheme-position, broader phonological-context and local-neighbour-context levels.
- Aggregate-only output is guarded by tests; raw source words, reference strings and per-item predictions are not serialized.
- Extended the typed IPA inventory for documented labialized onsets and the source forms `əː` and `ə̯`. This preserves IPA token boundaries; it does not add unsupported Ukrainian correspondences. The target adapter remains fail-closed.
- Added regression coverage for onset/coda alternations, vowel-length structures, silent vowel carrier, high digraphs, labialized onset segments, IPA tokenization, engine/reference separation and aggregate-only serialization.
- Added the methodology/report to README and the documentation index; the detailed report is `docs/audits/current/MEKONGPHON-GRAPHEME-CONTEXT-ANALYSIS-2026-11-07.md`.

### Verified research evidence

- Full train-split diagnostic [42390734319 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42390734319), code checkpoint `16d267664beb25a9e26e9639aace42a2975582d1`.
- Full Verify [42390739133 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42390739133), same code checkpoint.
- Pinned MekongPhon train split: 6,219 rows; 5,820 structurally parsed (93.58%); 399 withheld; 9,883 syllables; 3,885/5,820 exact structural IPA strings (66.75% conditional concordance, not accuracy); 26,155 reference IPA tokens; 2,857 alignment edits; 163 insertions.
- Artifact SHA-256: `7d51559fc9d5ef7d173850d9237cbd62577c2b7b890e96d1e73a6f113d46938a`.
- Main source-profile differences requiring expert review: /ʋ/ versus /w/ for onset `ວ`; /iːə/ versus /iaː/ for `ຽ`; /aw/ versus /ao/ for `ເົາ`; /uːə/ versus /uaː/ for UO structures; /ɯːə/ versus /ɯːə̯/ for `ເືອ`; /ai/ versus /aj/ for `ໄ`/`ໃ`; /l/ versus /r/ for `ຣ`; /ɤː/ versus /əː/ for `ເີ`.
- These differences were not blindly copied into production rules. They may reflect source notation, dialect/profile, rhyme realization or lexical class. The train split is development evidence, not independent gold.

### Current verification boundary

- Code/test checkpoint with the additional direct-position and phonological-context distribution arrays: `b376296947c93b1ab01a4a26bdd5afcfc2e756db`.
- Exact-head train diagnostic [42391252559] and Verify [42391258130] were queued/pending at the last check. Do not claim these two runs passed until GitHub Actions reports success.
- The earlier successful 42390734319/42390739133 pair verifies the base contextual analyzer and IPA inventory at `16d267...`; it does not verify the later distribution-output and aggregate-only test additions.

### Remaining acceptance work

1. Confirm exact-head diagnostic and Verify on the latest code/test commit; inspect the generated position, phonological-context and local-context distributions.
2. Review the 399 withheld rows by warning family and only extend parsing with primary orthographic evidence.
3. Obtain qualified Vientiane review of the source-profile differences before changing corresponding vowel, glide or `ຣ` rules.
4. Independent ClippyFirst IPA gold remains 0; dictionary references must not be promoted into gold.
5. Manual accessibility QA, npm lockfile/clean-install reproducibility and broader source-component reuse terms remain separate release blockers.



## Latest branch and documentation checkpoint — 2026-11-07

- Documentation/report checkpoint branch head before this handoff amendment: `9a276b80e26c073dd75c43d0b359c89b926b26e8`.
- PR #140 remains open; base `benchmark/mekongphon-immutable-inference-20261107`; branch is 278 commits ahead of `main`, 0 behind. `main` remains untouched.
- Current report is `docs/audits/current/MEKONGPHON-GRAPHEME-CONTEXT-ANALYSIS-2026-11-07.md`; README and docs index now state the grapheme-role/context rule contract.
- Latest completed code Verify and base context diagnostic are 42390739133 and 42390734319 on `16d267664beb25a9e26e9639aace42a2975582d1`. The later expanded positional/broader-context distributions and aggregate-only test guard have pending exact-head diagnostic 42391252559 and Verify 42391693342; await both before marking MEKONG-GRAPHEME-002 DONE_VERIFIED.
- No production pronunciation rules were copied from raw dictionary word mappings. The engine's positional registry rules are preserved; IPA inventory tokenization was extended for documented labialized units and `əː`/`ə̯`; unsupported Ukrainian adaptations remain fail-closed.

## Final branch-head reconciliation — 2026-11-07

- Branch head before this final handoff update: `98241b8e751bcf5004bf4e46313c7b5836337558`; PR #140 remains open; 278 commits ahead of `main`, 0 behind. `main` remains untouched.
- Exact-head Verify [42391831295] is pending; last completed full Verify [42390739133 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42390739133) covers base contextual-analyzer checkpoint `16d267664beb25a9e26e9639aace42a2975582d1`.
- Expanded position and broad phonological-context arrays plus aggregate-only tests are in `b376296947c93b1ab01a4a26bdd5afcfc2e756db`; diagnostic [42391252559] is still pending. Keep MEKONG-GRAPHEME-002 PARTIAL until both runs pass.
- The report and README/index now document the positional/contextual approach. The train split remains research-only development evidence, not independent gold.


## Current evidence reconciliation — 2026-11-07

- MekongPhon project rights are `DONE_VERIFIED (owner-confirmed)` per the repository owner's explicit confirmation in the prior project conversation. This supersedes older `UNKNOWN`/`BLOCKED` rights notes copied into the historical PR #140 handoff; it is not an independent legal opinion.
- The immutable neural benchmark is adapter-backed: both model checkpoints are invoked through `MekongPhonEngine.predict_raw_ipa()`; one full `transcribe()` smoke per model verifies raw IPA retention, pinned revision and fail-closed target adaptation. The exact run and final branch SHA are recorded in the current audit after CI.
- The potential minor-syllable selector remains a candidate-only uncertainty flag, not a neutral-tone assignment. It is narrowed to supported/core onsets and a supported major-weighted following syllable; known C0-excluded palatal/velar nasals are not selected. Independent Vientiane review remains required.


## IPA-to-Ukrainian target-adapter and accessibility follow-up — 2026-11-07

- Ported the reviewed target-policy work from PR #141 into this single continuation branch. PR #141 remains open and untouched; main remains unchanged.
- The Python adapter applies initial /j/ + monophthong yodation within each explicit syllable span of a typed PhoneticResult; medial/coda /j/ remains й. A following vowel sequence is not collapsed by the yodation shortcut. The browser adapter mirrors the same rule for its per-syllable typed result.
- The target registry now maps /aw/ to ав rather than ау, matching the project’s stated /w/ → в convention. This is a project orthographic policy, not a claim of phonetic identity or a validated Ukrainian standard. Shared Python/browser fixtures cover initial yodation, medial/coda /j/, diphthong preservation and /w/.
- Added the three target-policy/adapter documents that were linked from the documentation index but absent from this branch: docs/ukrainian-target.md, docs/ipa-to-ukrainian-adapter.md, and docs/lao-ukrainian-practical-transcription.md.
- package-lock.json is present and Verify runs npm ci --no-audit --no-fund; the exact-head successful run at 276bf3ba97f1cf842140cf28282eeb6af7d0e598 confirms clean locked installation (3 packages). DEP-001 — DONE_VERIFIED.
- UI automation covers keyboard skip-link/focus traversal, named landmarks/controls/live regions, responsive layouts at 320/390/640/768 CSS px, and touch-emulated 390×844 interaction. A new 200%-zoom emulation was added after that successful run and is awaiting exact-head verification. These automated checks do not substitute for manual NVDA/VoiceOver/TalkBack testing or physical device/browser zoom QA. UI-001 — PARTIAL.
- The initial adapter replacement omitted the public phonetic_result_from_ipa re-export and failed 12 Python imports. This was fixed before the successful 276bf run; the intermediate failure is not current.
- Successful exact-head Verify 42414862794: 247 Python tests, 122 Node tests, 9 Chromium tests; npm ci, data/evidence audit, build, generated-data reproducibility and built-page checks all passed. This verifies the multi-syllable adapter and new tests before subsequent target-convention/browser changes.
- Exact-head verification for target yodation, /w/ policy and 200% zoom must be recorded from the current branch tip after CI completes. Independent adjudicated IPA gold remains 0; linguistic accuracy is not inferred from software tests.


## Grapheme-level provisional IPA preview integration — 2026-11-07

- Ported PR #142's grapheme inventory and conservative preview backend onto the single continuation branch, preserving the stricter C0/minor-syllable selector already present in this branch. PR #142 remains open and untouched; main remains unchanged.
- Added a Unicode 18 Lao-block inventory with 83 assigned code points, each linked to source and claim IDs and classified by scope/role/status. Unicode data establishes codepoint names/identity only; it does not license phonetic assignments.
- Added typed GraphemeEvidence/GraphemePreview objects. Preview uses registered positional onset or onset-cluster IPA and only parser-confirmed complete vowel/coda structures; unresolved graphemes stay explicit. Tone is never inferred. Preview segments and result are PROVISIONAL and cannot pass the target adapter's SUPPORTED-only gate.
- Added Python API/CLI fallback and tests for unconsumed suffixes, malformed tone marks, partial onset, Pali-only characters, complete-syllable no-fallback, and inventory coverage.
- Corrected the fallback coda-role assignment to locate the actual coda grapheme rather than assuming the last code point (a trailing tone mark must not be mislabeled as a coda).
- Browser UI still does not render this preview. Keep the feature PARTIAL until exact-head CI and browser integration/QA are complete.


## Browser grapheme-preview parity and exact verification — 2026-11-07

- The browser engine now exposes the same separate PROVISIONAL grapheme preview as the Python API/CLI. The UI labels it explicitly as an unconfirmed preview and shows unresolved graphemes; accepted IPA and Ukrainian output remain null/withheld.
- Browser preview uses the same registered positional onset/cluster correspondences and parser-confirmed complete vowel/coda structures, plus the generated 83-codepoint Unicode inventory. It never invents IPA for Pali/Sanskrit or Khmu entries and never infers tone.
- For malformed/multiple tone marks, the browser reparses only the tone-stripped surface to recover segmental structure; tone metadata is still withheld. This fixes the early-return path that previously lacked onset/vowel details for preview.
- The browser-data generator and committed data mirror now include the Unicode inventory. Exact-head generated-data reproducibility passed.
- Exact-head Verify 42416380324 SUCCESS on 4d2ebc2c9348ac4952869492095e82d0a22dcdc4: 260 Python tests, 126 Node tests, 10 Chromium tests; npm ci, corpus validation, repository/evidence audit, build, generated-data drift, browser tests and built-page/asset assertions all passed.
- Intermediate failures were not hidden: the first browser preview test exposed the malformed-tone early-return path; a separate generator newline issue was corrected; the final exact-head run is green.
- LAO-GRAPHEME-PREVIEW-001 — DONE_VERIFIED (engineering implementation and automated verification). This does not establish pronunciation accuracy or expand the canonical phonological inventory. All preview hints remain sourced from existing registry entries and are explicitly provisional.
- UI-001 — PARTIAL: automated keyboard navigation, landmarks/live regions, 320–768px reflow, touch emulation, 200% zoom emulation and preview announcement pass. Manual NVDA/VoiceOver/TalkBack testing, physical mobile devices, actual browser 200%/400% zoom and deployed-site QA remain TODO.
- Independent adjudicated Lao IPA gold remains 0; no accuracy claim is made from the preview or software tests.


## Latest aggregate train-split diagnostic — 2026-11-07

- Run [42416253059 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42416253059) on code checkpoint 5abb431598900e5545a3e73f07c97f2ab319dd4d.
- 6,219 rows received; 5,820 fully structured; 399 skipped/withheld; 9,883 parsed syllables; 3,885 exact structural IPA strings (66.75% conditional on fully structured rows; 62.47% with full input denominator); 26,155 reference IPA tokens; 2,857 alignment edits, including 163 insertions.
- This is a training-split development diagnostic, not an accuracy benchmark or independent gold. It must not be used to tune directly against held-out comparator results.


## Final exact-head reconciliation — 2026-11-07

- Final branch head: 55c49da69a3c49519c54cb0c15451fe66e7d7edb on audit/repository-docs-structure-20261107; PR #143 remains open and mergeable against main. main remains at f40c1128302486b3589da9b16bae198ef3ad1d81.
- Exact-head Verify [42416565378 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42416565378): 260 Python tests, 126 Node tests, 10 Chromium tests; npm ci, independent IPA gold schema validation, repository/evidence audit, build, generated-data reproducibility, browser tests and built-page/asset assertions passed.
- DEP-001 (package-lock and npm ci) — DONE_VERIFIED. LAO-GRAPHEME-PREVIEW-001 — DONE_VERIFIED for engineering implementation and automated verification. UI-001 remains PARTIAL because manual assistive-technology, physical-device and deployed-site checks are not performed by CI.
- PRs #137–#142 remain open and untouched. PR #137–#140 implementation history is incorporated through the reviewed dependency stack; PR #141–#142 code was ported selectively while preserving the stricter C0 selector and branch-specific fixes.


## Accessibility continuation — 2026-11-08

- Starting checkpoint: branch head 074b2f5134878cd8b489af4d3257b28691807701; main remains f40c1128302486b3589da9b16bae198ef3ad1d81.
- MekongPhon rights are owner-confirmed as fully resolved in the prior project conversation. LIC-001 remains DONE_VERIFIED (owner-confirmed), not blocked.
- package-lock.json is committed and workflow uses npm ci --no-audit --no-fund. DEP-001 is DONE_VERIFIED.
- Added browser regression coverage for programmatic accessible names of interactive controls, methodology-page landmark/heading and keyboard skip navigation, forced-colors focus visibility, and reduced-motion behavior. Added forced-colors CSS rules for visible focus, link affordance and key surface borders.
- Exact-head CI for these latest changes is pending. Do not mark this new test batch verified until its push run completes successfully.
- UI-001 remains PARTIAL until manual NVDA/JAWS/VoiceOver/TalkBack, keyboard-only walkthrough on the deployed service, physical mobile touch-device testing, actual 200%/400% browser zoom and human visual review are recorded with device/browser/AT versions and findings. Automated Chromium emulation is not represented as those manual checks.


## Accessibility and dependency verification update — 2026-11-08

- Current branch head: `ed5120b7365f0759935f10742ccf5d3c316b7274`; PR #143 remains open and mergeable against unchanged `main` (`f40c1128302486b3589da9b16bae198ef3ad1d81`).
- Exact-head Verify [42418959070 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42418959070) and push Verify [42418955201 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42418955201): 262 Python tests, 126 Node tests, 13 Chromium tests. CI executed `npm ci --no-audit --no-fund`, `npm test`, build/generated-data checks and `npm run test:browser`.
- DEP-001 (lockfile + clean CI install with npm ci) — DONE_VERIFIED.
- LIC-001 (MekongPhon rights) — DONE_VERIFIED on owner confirmation; no legal blocker remains in this task ledger.
- Added `docs/accessibility-manual-qa.md` with explicit NVDA, VoiceOver, TalkBack, keyboard, physical mobile, actual browser zoom, forced-colors and visual review protocols. Its results log deliberately remains NOT RUN where a human/device session has not been performed.
- Added further Chromium coverage for screen-reader role/name exposure, keyboard-operable disclosure controls, and 400%-equivalent reflow. These are automated emulation/regression checks, not evidence of real assistive-technology sessions or physical devices. Await exact-head CI before marking this latest batch verified.
- UI-001 remains PARTIAL until SR-01–SR-04, the deployed keyboard walkthrough, physical-device checks, actual browser zoom at 200%/400%, and human visual/contrast review are recorded in `docs/accessibility-manual-qa.md`.


## Manual accessibility and dependency completion checkpoint — 2026-11-08

- Branch: `audit/repository-docs-structure-20261107`; exact head: `42e2262b52676e058b45a12f2e9be39cf8bf0319`. PR [#143](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/143) remains open and mergeable against unchanged `main` at `f40c1128302486b3589da9b16bae198ef3ad1d81`.
- Exact-head Verify [42460222889 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42460222889): 262 Python tests, 126 Node tests and 17 Chromium tests. The same run passed independent IPA gold schema validation, repository/evidence audit, external-G2P CLI validation, `npm ci --no-audit --no-fund`, browser engine tests, build, generated-data reproducibility, Chromium UI tests and built-page/relative-asset checks.
- Added an automated 44×44 CSS-pixel hit-area audit for visible primary navigation links, skip link, buttons and disclosure summaries at 320/390/768/1280 CSS px. It exposed that the brand link's hit box was only 38px high; raised its minimum height to 44px. A first test run then correctly exposed the hidden romanization disclosure as a zero-size DOM element; the audit now excludes non-rendered controls, and exact-head CI passes.
- `package-lock.json` + clean `npm ci` remain DONE_VERIFIED (DEP-001). MekongPhon rights remain DONE_VERIFIED by owner confirmation (LIC-001).
- TGT-01 (automated target-size regression) — DONE_VERIFIED. UI-001 remains PARTIAL: manual NVDA/JAWS/VoiceOver/TalkBack sessions, physical phone/tablet checks, actual browser zoom at 200%/400%, deployed-site keyboard walkthrough and human contrast/visual review are not performed here. See `docs/accessibility-manual-qa.md`; do not mark those human checks complete from Chromium emulation.
- No manual assistive-technology session or physical-device test is claimed. The independent adjudicated Lao IPA gold corpus remains 0; this accessibility work does not validate linguistic accuracy.


## Repository-wide audit and final engineering reconciliation — 2026-11-08

- **Starting default-branch commit:** `f40c1128302486b3589da9b16bae198ef3ad1d81`.
- **Single working branch:** `audit/repository-docs-structure-20261107`; reused the existing PR #143 branch rather than creating parallel branches or replaying already-integrated work.
- **Final verified code/documentation head before this audit addendum:** `dd07adcd7d709ea5e1b8f94c3556965eefda73c9`.
- PR [#143](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/143) remains open, mergeable and based directly on the unchanged main SHA above. GitHub reports 78 changed files, 6,391 additions and 270 deletions; the branch compare reports 451 commits ahead and 0 behind. No merge, force-push, release, deployment, settings change or deletion was performed.
- **Exact-head Verify [42460320528 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42460320528)** ran on the exact `dd07adcd` SHA. Hosted results: 262 Python tests, 126 Node tests, 17 Chromium tests; clean `npm ci --no-audit --no-fund`; independent IPA corpus structural validation; repository data/evidence audit; external-G2P harness syntax/CLI; build; generated-data reproducibility; built-page/relative-asset checks.
- No local checkout/runtime test execution is claimed. Verification evidence for this session is the exact-head GitHub Actions run and read-only GitHub repository/PR/tree inspection.

### Current task ledger

| Task | Status | Evidence / acceptance boundary |
|---|---|---|
| Repository audit and structure | DONE_VERIFIED | Full tree, architecture, data ownership, docs index, CI and PR stack inspected; latest audit in `docs/audits/current/REPOSITORY-WIDE-AUDIT-2026-11-08.md`. |
| PR-stack reconciliation | DONE_VERIFIED | PR #137–#142 inspected; integrated changes retained in the single PR #143 continuation branch; source PRs left open and untouched. |
| Typed IPA → Ukrainian adapter | DONE_VERIFIED (engineering) | Python/browser typed boundary and regression suites pass; linguistic accuracy is not implied. |
| Dynamic structural syllable segmentation and tone-mark validation | DONE_VERIFIED (engineering) | Exact-head Python/Node suite and data audit pass; not lexical word segmentation. |
| MekongPhon optional inference and benchmark | DONE_VERIFIED (engineering) | Immutable model revisions and aggregate benchmark workflows recorded; owner-confirmed project rights; external reference is not independent project gold. |
| Grapheme inventory and provisional preview | DONE_VERIFIED (engineering) | 83 assigned Lao-block code points; preview remains PROVISIONAL, tone-free and excluded from accepted target adaptation. |
| `package-lock.json` / clean Node install | DONE_VERIFIED | Exact-head `npm ci --no-audit --no-fund` passed. |
| Automated UI/accessibility regression | DONE_VERIFIED | 17 Chromium tests, including named semantics, keyboard, touch/reflow, forced-colors, reduced-motion and 44px target checks. |
| 44×44 CSS-pixel hit-area contract (TGT-01) | DONE_VERIFIED | Exact-head Chromium target-size assertion passes. |
| Manual accessibility (UI-001) | PARTIAL | NVDA/JAWS/VoiceOver/TalkBack sessions, physical devices, actual browser zoom, deployed keyboard walkthrough and human visual/contrast review remain NOT RUN. |
| Independent adjudicated IPA gold | BLOCKED | Gold/annotation/adjudication files remain empty; independent gold count 0. Acceptance requires rights-eligible source-located items, two independent qualified annotators, separate qualified adjudicator, controlled blind intake, frozen splits and expert-approved convention/coverage. |
| Linguistic accuracy / release approval | BLOCKED | No empirical accuracy claim is supportable without independent adjudicated gold and specialist review. |
| Broad dialect, lexical-name and unsupported-script coverage | PARTIAL / TODO | Continue only with scoped sources and qualified linguistic review; unsupported values remain withheld. |

### Current branch and PR disposition

- PR #143 is the sole continuation branch for this work. It contains the reviewed dependency work from PRs #137–#140, the typed target-adapter changes from #141 and the grapheme inventory/preview from #142.
- PRs #137–#142 remain open and unmodified; they were not blindly merged, retargeted or closed. Their changes are represented in the consolidated PR #143 branch. Review/merge should be performed as one coherent PR #143 integration after the owner's normal review.
- `main` remains unchanged at `f40c1128302486b3589da9b16bae198ef3ad1d81`. The successful exact-head run is for PR #143, not main.

### Readiness

**Engineering-verified research prototype; not release-ready or linguistically validated.** The configured engineering gates pass on the exact branch head. Independent adjudicated IPA gold remains empty, empirical accuracy is not measured, and manual assistive-technology/physical-device QA remains incomplete. No claim of a production-ready linguistic system is made.


## Documentation-audit head verification — 2026-11-08

- Updated the canonical audit index, repository README, documentation index, codebase map, implementation map, web architecture, validation guide, accessibility QA log and this handoff. Added `docs/audits/current/REPOSITORY-WIDE-AUDIT-2026-11-08.md` as the latest consolidated report. The 2026-11-07 report remains historical for its inspected main baseline.
- Corrected README/validation install instructions to use lockfile-driven `npm ci --no-audit --no-fund`; corrected the implementation guide so dynamic structural syllable segmentation is not incorrectly described as future work.
- Exact documentation-batch commit: `e274789704251dfba238f50312b7b6c672febd77`. Exact-head Verify [42462423663 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42462423663) ran on that commit: 262 Python, 126 Node and 17 Chromium tests; IPA corpus structural validation, repository data/evidence audit, external-G2P CLI, `npm ci`, build, generated-data reproducibility and built-page/relative-asset checks all passed.
- PR #143 remains open and mergeable against unchanged main `f40c1128302486b3589da9b16bae198ef3ad1d81`. This remains the single working branch; PRs #137–#142 were left open and untouched.
- No code/data/runtime changes were made in this documentation batch. The engineering result remains a research prototype: independent adjudicated IPA gold = 0; UI-001 manual assistive-technology/physical-device/real-browser-zoom review remains PARTIAL.


## Final exact-head verification after documentation reconciliation — 2026-11-08

- Final code-and-documentation head tested by CI: `ceea7491363093b4704c2131320bf81e2201d04a` on `audit/repository-docs-structure-20261107`.
- Exact-head Verify [42462529811 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42462529811) ran on that exact SHA. Results: 262 Python tests, 126 Node tests, 17 Chromium tests; IPA corpus structural validation, repository data/evidence audit, external-G2P CLI validation, clean `npm ci --no-audit --no-fund`, build, generated-data reproducibility, and built-page/relative-asset assertions all passed.
- This run verifies the final README audit pointer, corrected `npm ci` instructions, updated implementation/codebase maps, current audit index, accessibility log and handoff as committed at that head.
- PR #143 remains open and mergeable against unchanged main `f40c1128302486b3589da9b16bae198ef3ad1d81`; GitHub reports 82 changed files, 6,727 additions and 310 deletions. PRs #137–#142 remain open and untouched.
- Remaining acceptance boundaries are unchanged: UI-001 manual accessibility is PARTIAL; independent adjudicated IPA gold is empty (0); empirical linguistic accuracy is not measured. No production/release-ready claim is made.


## Final branch closeout — 2026-11-08

- Final branch head at closeout: `74b178654e9825bdcfa5b83fd31603b9cc74cd69`, branch `audit/repository-docs-structure-20261107`; PR #143 is open and mergeable against main `f40c1128302486b3589da9b16bae198ef3ad1d81`.
- Exact-head Verify [42462626019 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42462626019) ran on that exact SHA: 262 Python, 126 Node and 17 Chromium tests; locked npm install, corpus/schema validation, data/evidence audit, external-G2P CLI, build, generated-data reproducibility and built-page checks all passed.
- Current PR diff at closeout: 82 files, 6,736 additions, 310 deletions. GitHub compare reports 454 commits ahead and 0 behind; this includes the reconciled dependency-stack ancestry and is not a measure of distinct task count.
- Internal relative-link validation of the nine updated README/index/audit/code-map/architecture/validation/accessibility documents found **0 missing local targets**.
- Final blockers remain exactly scoped: UI-001 manual accessibility PARTIAL; independent adjudicated IPA gold BLOCKED at 0 records; linguistic accuracy NOT MEASURED. The project remains an engineering-verified research prototype, not release-ready.
- Main was not changed. PRs #137–#142 remain open and untouched. No release, merge, deployment, force-push, branch deletion or settings change was performed.



## Post-merge Pages publication and benchmark closeout — 2026-11-08

- PR #143 was squash-merged into `main`; merge commit: `c3ba58c0e0e6ba64821abe4c9d46c75ff559b2b4`.
- GitHub Pages workflow [42463361038 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42463361038): Node browser regression, static build, generated data, Chromium UI tests, deployment artifact checks, Pages deployment and deployed-asset smoke checks all passed.
- Live site https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/ returned HTTP 200 after deployment.
- The earlier handoff statements that PR #143 remained open and main remained unchanged are historical and superseded by this section.
- Three-engine comparative benchmark artifact [13591561425](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42416252986/artifacts/13591561425) was downloaded and inspected. Updated metrics are recorded in `docs/research/LAO-G2P-THREE-ENGINE-BENCHMARK-2026-11-07.md`.
- Current remaining acceptance: independent adjudicated Lao IPA gold = 0 (BLOCKED); empirical linguistic accuracy is not validated; manual NVDA/JAWS/VoiceOver/TalkBack, physical mobile and actual 200%/400% browser zoom QA remain PARTIAL.
- Status: GitHub Pages publication DONE_VERIFIED; research prototype published; not linguistically validated or release-ready.


## Deterministic MekongPhon rule-port continuation — 2026-11-08

This section supersedes earlier branch/main/PR snapshots above for the work in PR #146.

### Starting state and branch

- Starting `main` commit: `c0d7218da907dbe0bae6cadb42824ca0cd09b83a` (after PR #144).
- Dedicated branch: `feat/deterministic-mekongphon-reference-profile-20261108`.
- Pull request: [#146 — Add deterministic MekongPhon-reference IPA rule profile](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/146), currently draft/open.
- The branch preserves the existing deterministic rules as the default. No change was made to `main`.

### Work completed

- Added `ipa_profile="mekongphon-reference"` to Python `analyze()` and CLI `--ipa-profile mekongphon-reference`.
- Ported the same profile contract into `web/engine.js` as `analyze(text, { ipaProfile: "mekongphon-reference" })`; browser UI remains on default `vientiane`.
- Transferred nine dominant vowel-structure correspondences and two onset correspondences from aggregate contextual diagnostics of the pinned MekongPhon training split. The profile uses no neural weights, does no runtime model download, does no word-level lookup and does not change tone selection.
- Profile overrides are included in typed-IPA provenance and rules. The IPA remains the boundary consumed by the Ukrainian adapter.
- Added Python and Node regression tests, including a full test over all nine vowel overrides and checks that uncertain `ຣ` remains uncertain.
- Added the held-out profile benchmark workflow and documented the source split, immutable revisions, limitations and results.
- Updated README, docs index, codebase map, evidence claim registry and this handoff.

### Held-out comparison

Successful run [42467190935](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42467190935), artifact [13612311669](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42467190935/artifacts/13612311669), code checkpoint `e46b0cafa9c1b2d47c746d4258e3b1d624e26d7c). Frozen 100-row MekongPhon holdout SHA-256: `5351af5ed545f68886a99f0e8d88c91fdbdf46c4df885d40e166b8a3b32cd241`. Neural non-tonal model revision: `d6ea20cb73eaab8f3adc4eb044e61bdb9bef3f5b`, beam width 5.

| Engine | CER / full 100 | Exact matches | Coverage |
|---|---:|---:|---:|
| Default Vientiane rules | 11.46% | 69/100 | 97% |
| Deterministic MekongPhon-reference profile | **6.64%** | **90/100** | 97% |
| MekongPhon Neural | 6.64% | 82/100 | 100% |

On the shared 97 words: profile CER 1.40% (8/570 edits) versus neural 5.79% (33/570); profile 90 exact matches versus neural 81. The profile matches the neural model's full-set CER while exceeding its exact matches, but it still withholds 3% of inputs. One-run CPU mean latency (model load excluded): profile 1.38 ms/input; neural 58.08 ms/input. Runtime errors: 0. This is agreement with a dictionary-seeded reference, not independent accuracy.

### Verification

- Exact-head Verify [42467409253 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42467409253) ran on code checkpoint `aca31b594b06d1b7ab3381171b56ff745fde5985`: 271 Python, 129 Node and 17 Chromium tests passed; IPA corpus structural validation, `scripts/audit.py`, clean `npm ci`, browser tests, build, generated-data drift and built-site browser checks all passed. Subsequent commits in this continuation only update handoff/audit metadata; runtime and benchmark code are unchanged.
- Dedicated held-out benchmark [42467190935 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42467190935) passed with zero runtime errors and aggregate-only warning categories.
- Remaining coverage diagnostics: `UNCONSUMED_AFTER_VOWEL` (3 warnings) and `MALFORMED_TONE_MARK_ORDER` (1 warning). These are intentionally withheld; no neural fallback or guess was added.
- The visible web UI has no profile selector yet; the profile is exposed through Python/CLI and browser-engine API only.

### Artifact-retention note

An early diagnostic artifact from run [42467038446](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42467038446), artifact ID `13612136875`, included a few exact unconsumed remainder fragments in warning diagnostics. This was corrected: later artifacts contain only aggregate warning categories and the benchmark workflow retention was reduced to one day. The available GitHub connector exposes artifact download/listing but not deletion, so the earlier artifact could not be removed during this run and retains its original expiry. No source rows, IPA references or per-item predictions were stored in that artifact.

### Current task ledger

| Task | Status | Evidence / acceptance boundary |
|---|---|---|
| Deterministic MekongPhon-reference IPA profile — Python | DONE_VERIFIED (engineering) | API/CLI, provenance and 270-test Python suite |
| Deterministic MekongPhon-reference IPA profile — browser engine | DONE_VERIFIED (engineering) | Same opt-in profile in JS; 129 Node tests and 17 Chromium tests |
| Reference-profile comparison against pinned neural engine | DONE_VERIFIED (comparative only) | Run #42467190935; CER 6.64% vs neural 6.64%; profile coverage 97% vs neural 100% |
| Remaining three percent of holdout coverage | PARTIAL / EVIDENCE-LIMITED | Unconsumed suffixes and malformed tone-mark order remain withheld; acceptance requires scoped primary orthography evidence and regression cases, not copying holdout IPA |
| Visible UI profile selector | DEFERRED | Not required for the engine parity experiment; default web UI remains Vientiane |
| Independent adjudicated IPA gold | BLOCKED | Independent gold count remains 0; requires two independent qualified annotators and separate adjudicator |
| Manual screen-reader / physical-device / actual zoom QA | PARTIAL | NVDA/JAWS/VoiceOver/TalkBack, physical mobile and 200%/400% browser zoom remain NOT RUN |
| Linguistic accuracy / production release | BLOCKED | Dictionary-seeded benchmark is not independent gold; qualified Lao phonetics review still required |

### Branch and PR disposition

- PR #146 remains draft/open; it is not merged.
- PR #145 ("Make MekongPhon Neural the primary Lao-to-IPA stage") was left open and untouched because this task explicitly keeps the deterministic engine primary.
- PRs #137–#142 remain open and untouched; their integrated work is already present on the starting mainline after PRs #143/#144.
- No force-push, branch deletion, merge, release, deployment or external settings change was performed.

### Readiness

The deterministic reference profile now matches MekongPhon Neural's full-set CER and exceeds it on exact matches, but has 97% rather than 100% coverage and is only validated against a dictionary-seeded holdout. The repository remains a published engineering-verified research prototype, not independently accuracy-validated or production/release-ready.


## Independent HVULao 1k three-engine stress benchmark — 2026-11-08

This section supersedes the earlier PR #147 description that said no completed run/artifact had been verified.

### Source and scope

- Dedicated branch: `benchmark/hvulao-1k-three-engine-20261108`.
- Draft PR: [#147](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/147), stacked on PR #146 so the opt-in reference profile is tested without merging either PR to main.
- Dataset: [HaHVU/HVULao_NLP](https://github.com/HaHVU/HVULao_NLP), immutable revision `ec8be4f1a541f3a5c76b4ebda39a9b2795d5c568`, `Datatest1k/testorgin1000.txt`, Git blob SHA-1 `947448807484bb994877ae5d32cba1cfdd5e2d9b`; [Mendeley Data v2, DOI 10.17632/5zwym7kwn8.2](https://doi.org/10.17632/5zwym7kwn8.2), CC BY 4.0.
- 1,000 raw text rows. The paired annotations are segmentation/POS, not IPA. This is a sentence-domain stress/coverage/runtime/disagreement test, **not an IPA accuracy benchmark**. No gold IPA CER or accuracy claim is possible.
- The script downloads exact Git blob bytes, checks the blob SHA, preserves every row, and persists aggregate metrics only (no source sentences or per-row predictions).

### Successful execution and metrics

- Successful workflow [#42486829108](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42486829108), code checkpoint `535d55e169ed518eb54113cb1980347e62240539`.
- Aggregate artifact [13620465276](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42486829108/artifacts/13620465276), SHA-256 `b0daf8011612c86d970d5e482d0f4f9a747c59a68fa58c4afb37c039026305a3`.
- Python 3.12, CPU PyTorch 2.6.0, Transformers 4.49.0, Hugging Face Hub 0.29.3; model `byumatrixlab/lao-ipa-nontonal` revision `d6ea20cb73eaab8f3adc4eb044e61bdb9bef3f5b`, beam width 5, CPU.

| Metric | Vientiane rules | MekongPhon-reference rules | MekongPhon Neural |
|---|---:|---:|---:|
| Complete sentence outputs | 35/1,000 | 35/1,000 | 888/1,000 |
| Sentence coverage | 3.5% | 3.5% | 88.8% |
| Rule syllables with IPA | 16,047/20,150 | 16,047/20,150 | — |
| Rule syllable IPA coverage | 79.64% | 79.64% | — |
| Mean latency | 15.82 ms | 15.43 ms | 405.70 ms |
| Median latency | 15.04 ms | 14.59 ms | 380.27 ms |
| p95 latency | 30.25 ms | 30.05 ms | 732.66 ms |
| Unexpected runtime errors | 0 | 0 | 0 |

Only 35 sentences are complete in all three systems. On that shared subset, pairwise disagreement CER (whitespace removed; tone/length retained) is: Vientiane vs reference 7.75%; Vientiane vs Neural 13.67%; reference vs Neural 6.47%. This is output disagreement, not accuracy. The reference profile does not expand rule-engine IPA construction coverage on this dataset; it changes output conventions and status distribution.

The neural wrapper rejected 112 rows before inference: 56 by the 128-code-point source limit and 56 by its current Unicode validator. The validator permits Lao-block characters, whitespace and a narrow ASCII set; corpus typographic punctuation/zero-width formatting characters are among rejected forms. These are explicit input-contract rejections, not runtime errors. Do not silently strip, truncate or split without a separately specified and tested normalization policy.

Interpretation: the neural wrapper has substantially greater complete-sentence coverage on this raw text split. Rule engines construct IPA for 79.64% of analyzed syllables, but their all-or-nothing complete-sentence coverage is only 3.5%; unsupported syllables prevent a sentence from being presented as complete. The 35-sentence shared subset is too small for broad linguistic conclusions. No engine is proven more accurate.

Full report: [HVULao 1k three-engine sentence-domain stress benchmark](research/HVULAO-1K-THREE-ENGINE-STRESS-2026-11-08.md). Dataset provenance/evidence boundary is also recorded in `docs/sources-and-evidence.md`.

### Execution history and corrections

- Initial runs failed before inference because the benchmark incorrectly required every row to contain a Lao-block character. Corrected to validate Lao presence at corpus level while preserving all rows.
- Raw GitHub content did not preserve the exact Git object bytes for the SHA check. Switched to the pinned Git blob API and verified the actual blob SHA-1.
- Two full inference attempts then exposed expected wrapper `ValueError` input rejections; the benchmark originally misclassified them as runtime errors. It now separates known input-contract rejections from unexpected runtime errors.
- A subsequent full inference completed but exposed a missing syllable-counter initialization in the second rule stage. Fixed and reran the complete 1,000-row benchmark successfully.
- Final successful run #42486829108 completed every workflow step, including aggregate artifact upload. Earlier failed runs are diagnostic history, not evidence of engine accuracy/failure.

### Full repository verification

- Added `benchmark/**` to the push branch filters in `.github/workflows/verify.yml` so benchmark branches receive the same repository verification as main/feature branches.
- Exact-head Verify [#42487885967 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42487885967) on commit `53f004233760ad1c336e0b1935d37eddccffdd81`: independent IPA gold structure validation PASS; `scripts/audit.py` PASS; 271 Python tests PASS; optional external-G2P harness compile/help PASS; clean `npm ci` PASS; 129 Node tests PASS; build/regeneration PASS; generated `web/data.js` drift check PASS; 17 Chromium browser tests PASS; built-page/relative-asset checks PASS.
- After synchronizing the base branch and resolving the single workflow overlap, final pre-handoff head `005a87c4b8f2a519e9934c32f877c3b5e2ae2130` also passed exact-head Verify [#42488245976 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42488245976) with the same complete check set: 271 Python, 129 Node and 17 Chromium tests; corpus validation, repository audit, clean install, external-G2P CLI, build, generated-data drift and built-site checks all PASS.

### Updated task ledger

| Task | Status | Evidence / acceptance boundary |
|---|---|---|
| Pin/integrity-check independent 1k source rows | DONE_VERIFIED | Successful run #42486829108 verified immutable revision and exact Git blob SHA-1 |
| Run all three engines over all 1,000 rows | DONE_VERIFIED (engineering stress test) | #42486829108; 0 unexpected runtime errors |
| Aggregate sentence/syllable coverage and latency | DONE_VERIFIED | Artifact 13620465276; aggregate-only |
| Pairwise output disagreement | DONE_VERIFIED (comparative only) | Shared n=35; not accuracy |
| Expand neural wrapper Unicode/length acceptance | TODO / evidence-limited | Define a source-safe policy for typographic marks, zero-width formatting and >128 code-point rows; regression-test before changing behavior |
| Improve deterministic full-sentence coverage | TODO / evidence-limited | Investigate unsupported parser/phonology categories with primary Lao evidence; keep uncertain outputs withheld |
| Independent adjudicated IPA gold | BLOCKED | 0 gold records; requires qualified independent annotation and adjudication |
| Production linguistic acceptance | BLOCKED | No gold IPA accuracy evidence or qualified specialist sign-off |

### Branch and readiness

- PR #147 remains draft/open and unmerged; PR #146 remains draft/open and unmerged. No mainline change was made.
- PR #146's base branch advanced by one commit (`ad5bf2a61480ea255a9b83ca6f662471d7606e84`) adding the benchmark workflow to its PR base. PR #147 was synchronized with a two-parent merge commit `110a408057bc1143b466304cff6d57c4f074bbe8`; the only overlapping file was the workflow, and the benchmark-branch version was retained (it additionally enables its own push trigger). Compare now reports 21 commits ahead, 0 behind; PR #147 is mergeable and remains draft/open. This was a branch synchronization, not a PR merge or mainline change.
- This is a successful engineering stress benchmark, not linguistic validation. Repository remains a research prototype, not independently accuracy-validated or production/release-ready.


## HVULao benchmark latency denominator correction — 2026-11-08

The first HVULao artifact (schema 1.0) timed every rule-engine call but omitted neural calls rejected before inference. This made the reported neural mean/p95 conditional on successful inference and therefore not directly comparable with the rule-engine means. No coverage, IPA output or error count was affected.

- Benchmark script now emits both `successful_inference_latency` and `all_attempt_latency`; the latter includes all 1,000 attempts and is the fair end-to-end comparison.
- Two corrected full runs on code commit `61b21237d57fc519dfff40ee22ed0649df2050e0` both succeeded: push [#42488814477](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42488814477), artifact `13620542012`, SHA-256 `cf7df0db5181de3d7a4b70e2cfb96f092510efdd7107a13b238c2e53fac626d8`; pull request [#42488818208](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42488818208), artifact `13621285664`, SHA-256 `d5ebe048e328e06b9b107062433a1b3f191f039c77ed56142d88704727fc325a`.
- All-attempt mean / median / p95 ranges: Vientiane `13.50–13.53 / 12.81–12.87 / 26.00–26.17 ms`; reference rules `13.24–13.34 / 12.53–12.72 / 25.72–26.00 ms`; Neural `209.58–262.84 / 202.98–256.59 / 430.65–533.69 ms`.
- Neural successful-inference-only (n=888) ranged: mean `236.00–295.97 ms`, median `218.89–276.26 ms`, p95 `435.22–542.77 ms`. Model load and initial smoke inference excluded. Treat latency as host-dependent.
- Coverage unchanged: 35/1,000 (3.5%) for each rule profile; 888/1,000 (88.8%) Neural; 16,047/20,150 rule syllables with IPA; zero unexpected runtime errors.
- Exact-head full Verify [#42488814424 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42488814424) on commit `61b21237d57fc519dfff40ee22ed0649df2050e0`: 271 Python, 129 Node, 17 Chromium tests and corpus/audit/install/build/generated-data/built-site gates all passed.

Schema 1.0 latency numbers are retained only as historical diagnostics and are superseded for comparison by schema 1.1. The benchmark remains a sentence-domain stress test, not an IPA accuracy benchmark; no adjudicated IPA gold is present.


## Benchmark workflow de-duplication — 2026-11-08

The stacked PR's base branch already defines the benchmark on `pull_request` events targeting `feat/deterministic-mekongphon-reference-profile-20261108`. The benchmark branch had additionally enabled a branch-specific `push` trigger, so every commit to PR #147 launched two identical full 1k neural runs (push and pull_request). Removed only the redundant push trigger from the PR branch workflow. The base-branch PR trigger and manual `workflow_dispatch` remain; future head updates should run one benchmark instead of two. This is workflow efficiency only; no engine, dataset, or benchmark metric changed.


## Five-source Lao benchmark portfolio — research inventory, 2026-11-08

The requested portfolio of five distinct evaluation sources is now identified. **Only the first two have been executed in this session**; the remaining three are candidates with explicit evidence/access limitations. Do not present this inventory as five completed benchmark runs or five IPA-accuracy tests.

| # | Source / benchmark | Intended use | Status | Evidence boundary / next acceptance |
|---:|---|---|---|---|
| 1 | MekongPhon held-out 100-entry orthography–IPA split | Lexical three-engine comparison; CER and tone diagnostics | DONE_VERIFIED (comparative, reference-relative) | Existing report `docs/research/LAO-G2P-THREE-ENGINE-BENCHMARK-2026-11-07.md`; MekongPhon is not independent adjudicated project gold |
| 2 | [HVULao_NLP 1k raw-sentence test split](https://doi.org/10.17632/5zwym7kwn8.2) | Sentence-domain coverage, input rejection, runtime and output disagreement | DONE_VERIFIED (stress only) | Runs #42488814477, #42488818208 and final-head #42489525056; no IPA reference; paired labels are segmentation/POS |
| 3 | [Wiktionary Lao terms with IPA](https://en.wiktionary.org/wiki/Category:Lao_terms_with_IPA_pronunciation) | Weak external word-level IPA comparison | CANDIDATE / NOT RUN | Category reports 2,317 IPA-bearing pages (2,324 total at snapshot); CC BY-SA. Must pin a dump/snapshot, extract IPA, separate Vientiane from Luang Prabang/other labels, normalize notation conservatively, and mark contributor IPA as weak reference—not adjudicated gold |
| 4 | [FLORES-200 Lao devtest](https://huggingface.co/datasets/facebook/flores) | Independent sentence-domain stress/coverage test | BLOCKED pending gated dataset terms/access | Public card describes 1,012 devtest sentences and CC BY-SA 4.0, but dataset content requires accepting access conditions. No IPA reference; never score phonetic CER |
| 5 | [HPLT Chinese–Southeast Asian monolingual test set](https://huggingface.co/datasets/Moriton/chinese-southeast-asian-test) | Longer-input / domain stress test | BLOCKED pending manual access approval | Dataset card lists 2,000 Lao test rows (50–100 whitespace-delimited tokens); gated with manual approval. No IPA reference; use only as coverage/runtime stress after access is granted |

### Portfolio rules

- The portfolio contains **two executed benchmarks and three identified but not yet executable candidates**. The count of five refers to distinct evaluation sources, not five completed runs.
- Only MekongPhon and Wiktionary contain IPA-like references. MekongPhon is model-associated secondary reference data; Wiktionary is community-authored, mixed-dialect and not independently adjudicated. Neither substitutes for the project's independent IPA gold corpus (still 0 records).
- HVULao, FLORES-200 and HPLT are text-domain stress sets only. They can measure sentence coverage, fail-closed behavior, input acceptance and latency—not phonetic correctness.
- Do not bypass Hugging Face access gates, infer licensing from another dataset version, silently normalize source text, or promote weak references into `data/benchmark/gold.tsv`.
- Next executable benchmark candidate is Wiktionary after a pinned structured dump can be obtained and Vientiane entries can be separated reliably. FLORES-200 and HPLT remain access-blocked until the repository owner accepts their respective access terms / receives approval.


## Hybrid deterministic Lao engine continuation — 2026-11-08

### Starting point and branch

- Starting implementation checkpoint: PR #147 head `f3b8b3b7b919c3a32bd66ea8972f87461a82411e`, which is stacked on PR #146. This deliberately preserves the existing Vientiane baseline, MekongPhon-reference profile, and both benchmark branches without merging them.
- New dedicated branch: `feat/hybrid-deterministic-lao-engine-20261108`.
- New profile: `hybrid-deterministic`; existing `vientiane` default and `mekongphon-reference` compatibility profile remain available.
- No changes to `main`, production defaults, repository settings, or existing PR states.

### Implemented in this continuation

- Added `src/lao_ukrainian/hybrid_rules.py`: immutable rule-match records, exact/list condition matching, priority then specificity selection, order-independent tie handling, and explicit conflict rejection when equally ranked rules disagree.
- Added `hybrid-deterministic` profile: Vientiane phonology remains the base; the existing nine vowel and two onset correspondences are applied through the rule selector. No new IPA values or unsupported context exceptions were invented.
- Added rule IDs and hybrid provenance to the typed IPA result. Tone selection and Ukrainian adaptation remain separate and unchanged.
- Exposed the profile through Python API, CLI and browser API. The visible browser UI and production default remain Vientiane.
- Added Python and browser tests for parity, baseline fallthrough, provenance, tone preservation, rule specificity, declaration-order independence and conflict rejection.
- Extended both held-out MekongPhon and HVULao 1k benchmark scripts to include the hybrid profile as a separate engine. These updated benchmark scripts have not yet produced new artifacts at this checkpoint.
- Added `docs/research/HYBRID-DETERMINISTIC-ENGINE-2026-11-08.md` and updated README/codebase navigation.

### Task ledger

| Task | Status | Acceptance / evidence |
|---|---|---|
| Hybrid deterministic selector | DONE_VERIFIED | Exact-head Verify #42507135952: Python tests, rule-conflict tests and repository gates passed |
| Python API and CLI profile | DONE_VERIFIED | Exact-head Verify; hybrid is opt-in and does not invoke neural inference |
| Browser profile parity | DONE_VERIFIED | 132 Node tests and 17 Chromium tests passed in #42507135952 |
| MekongPhon 100-entry benchmark integration | DONE_VERIFIED (reference-relative) | Run #42507131648, artifact 13628190784; 90/100 exact, CER 6.64%, 97% coverage, 0 runtime errors |
| HVULao 1k benchmark integration | PARTIAL | Run #42507136055 on exact code SHA 4afd... still running at handoff update; no result may be claimed yet |
| Improve structural sentence coverage | TODO / evidence-limited | Investigate unresolved orthographic/parser categories using primary evidence; do not guess |
| Context-conditioned IPA rules beyond current 11 | TODO / evidence-limited | Need inspectable context-level training aggregates and independent evaluation; frequency alone is insufficient |
| Independent adjudicated IPA gold | BLOCKED | 0 adjudicated records; requires qualified independent annotation/adjudication |
| Production linguistic acceptance | BLOCKED | Requires independent IPA accuracy evidence and qualified Lao phonetics sign-off |


### Verified MekongPhon held-out benchmark result

- Run [42507131648 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42507131648) on code checkpoint `4afd51964532dd1f95b57eaeac36aea852b85228`.
- Aggregate artifact [13628190784](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42507131648/artifacts/13628190784), SHA-256 `7de8665161308fcaaa422c5c3534e181916c1958f59e88786c3521215d7f8c86d`.
- Vientiane: 69/100 exact, CER 11.46%, coverage 97%, mean 1.79 ms.
- MekongPhon-reference: 90/100 exact, CER 6.64%, coverage 97%, mean 1.40 ms.
- Hybrid deterministic: 90/100 exact, CER 6.64%, coverage 97%, mean 1.41 ms.
- MekongPhon Neural: 82/100 exact, CER 6.64%, coverage 100%, mean 60.51 ms.
- On the shared 97-word subset, hybrid exact 90/97 and CER 1.40%; Neural exact 81/97 and CER 5.79%. Hybrid runtime errors: 0.
- Interpretation: this is a one-run, non-tonal, dictionary-seeded reference comparison. It proves output parity with the existing reference profile on this test, not independent phonetic accuracy or generalized Neural-level coverage. Hybrid still trails Neural coverage by 3 percentage points here.

### Exact-head Verify result

- Pull-request Verify [#42507135952 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42507135952) and push Verify [#42507131646 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42507131646), both on `4afd51964532dd1f95b57eaeac36aea852b85228`.
- 276 Python tests passed; 132 Node tests passed; 17 Chromium tests passed.
- Corpus validation, repository data/evidence audit, external-G2P CLI compile/help, clean `npm ci`, browser build, generated-data reproducibility and built-site checks passed.
- An initial implementation checkpoint failed Python imports because a literal escaped newline was written in the profile registry. This was corrected in `4afd519...`; the exact-head runs above are green. The earlier failures are not represented as successful verification.

### Verification boundary and next actions

- GitHub Actions exact-head Verify and both updated benchmark workflows must run on the final branch head. Do not count prior PR #146/#147 workflow runs as verification of this branch.
- No local checkout or local test execution was available: outbound GitHub access from the shell environment failed DNS resolution. Repository changes were made through GitHub's authenticated file/branch APIs.
- If hosted CI fails, fix the code and rerun. After green verification, record exact run IDs, artifact IDs/hashes, engine outputs, coverage, runtime errors and latency here and in the current audit.
- The hybrid's first version intentionally reproduces the existing reference-profile mapping set through a safer, extensible selector. It is not yet evidence of Neural-level accuracy or coverage.

### Readiness

**PARTIAL implementation under hosted verification; research prototype, not release-ready.** The production default remains unchanged.


## Final hybrid-engine checkpoint — exact-head verification, 2026-11-08

- Final code checkpoint: `c705cf8ad782246c2d72c0d789a5e44e5196eca6`. Documentation continuation commits follow this checkpoint.
- Exact-head Verify [#42508759262 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42508759262): 280 Python tests, 134 Node tests, 17 Chromium tests; corpus validation, evidence/data audit, clean install, build, generated-data reproducibility and built-site checks all passed.
- Exact-head HVULao 1k benchmark [#42508759241 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42508759241), artifact 13628229661, SHA-256 `145966638988265a8f255163288e48de4fa8a0293941f0ec26643c7211fe7149`.
- Sentence coverage: Vientiane 669/1,000 (66.9%); MekongPhon-reference 669/1,000 (66.9%); hybrid deterministic 669/1,000 (66.9%); Neural 930/1,000 (93.0%). All engines had zero unexpected runtime errors.
- All three deterministic profiles constructed IPA for 97.85% of Lao syllables. Hybrid all-attempt latency was 16.28 ms mean / 30.32 ms p95; Neural was 375.98 ms mean / 725.19 ms p95.
- The new explicit passthrough contract preserves ASCII and corpus-observed punctuation unchanged without assigning IPA. It improves mixed-text input acceptance; it does not reduce the remaining 331 parser-withheld/failed sentences or close the Neural coverage gap.
- The 100-entry MekongPhon holdout remains reference-relative: hybrid 90/100 exact, 97% coverage; Neural 82/100 exact, 100% coverage. No independent adjudicated IPA gold exists.

### Revised task ledger

| Task | Status | Evidence / next acceptance |
|---|---|---|
| Hybrid selector, profile and provenance | DONE_VERIFIED | Exact-head Verify #42508759262 |
| Python/CLI/browser implementation | DONE_VERIFIED | 280 Python, 134 Node, 17 Chromium tests |
| Mixed-text passthrough | DONE_VERIFIED | Explicit PASSTHROUGH state, regression tests, benchmark schema 1.2 |
| MekongPhon 100-entry benchmark | DONE_VERIFIED (reference-relative) | Run #42508691092; 90/100 exact, 97% coverage; non-tonal, dictionary-seeded |
| HVULao 1k hybrid stress benchmark | DONE_VERIFIED (stress only) | Exact-head run #42508759241; 66.9% deterministic sentence coverage vs 93.0% Neural |
| Neural-level deterministic sentence coverage | TODO / evidence-limited | Needs evidence-backed parser/orthographic coverage; do not infer pronunciation from text-only data |
| Context-conditioned phonology beyond 11 rules | TODO / evidence-limited | Require context aggregates, held-out evaluation and primary-source review |
| Independent adjudicated IPA gold | BLOCKED | 0 adjudicated records; requires qualified independent annotation |
| Production linguistic sign-off | BLOCKED | No independent accuracy result or specialist acceptance |

### Branch / PR state

- PR #149 remains open as a draft on `feat/hybrid-deterministic-lao-engine-20261108`, based on the existing PR #147 benchmark branch. No merge was performed.
- PRs #146 and #147 remain unchanged and unmerged. The existing Vientiane default, visible browser UI and production behavior remain unchanged.
- Repository readiness: **engineering-verified research prototype; not linguistically release-ready**.


## Source-backed input and parser continuation — 2026-11-08

- Lao native digits U+0ED0–U+0ED9 are now explicit non-phonetic passthrough in Python and browser runtimes. They are preserved byte-for-byte at the character level, receive no IPA and bypass the Ukrainian IPA adapter. Python and browser regression tests cover this.
- Evidence is recorded in `data/evidence/claims.csv`: `CLM-LAO-NATIVE-DIGITS` (W3C Lao script fact) and `CLM-LAO-DIGITS-PASSTHROUGH` (project methodology). W3C source `SRC-W3C-LAO-LREQ` already existed in the source registry.
- Full Ueda (1994) article review confirms a restricted non-final short-open-/a/ CV- light syllable in polysyllabic Vientiane words, unstressed and without distinctive lexical tone. The engine already marks only a narrow initial candidate as unresolved; no speculative neutral-tone assignment or generalized medial rule was added.
- Enfield (2007) §3.1 supports a related C0V0 minor-syllable structure but is based on semi-rural conversational speech; it remains corroborating evidence, not a direct Standard Vientiane production rule.
- W3C also confirms spaces are phrase boundaries rather than reliable word boundaries, and multipart vowels can span several glyph positions. The existing dynamic syllable parser and source-indexed vowel registry already implement this general contract; no duplicate parser was added.

### New acceptance evidence

| Task | Status | Acceptance |
|---|---|---|
| Lao native digit passthrough | DONE_VERIFIED on code checkpoint | Python and browser tests passed in Verify #42509801841 (281 Python, 135 Node, 17 Chromium); later removal of a redundant browser pre-split is separately verified by #42509827961 |
| Source registry and claims update | PARTIAL pending final CI | `claims.csv` now records both script fact and implementation methodology; latest branch-head audit workflow must pass |
| Broaden minor-syllable rule | DEFERRED / evidence-limited | Requires orthographic examples and expert-reviewed Vientiane fixtures; current narrow candidate remains unresolved |


## Provisional grapheme-first fallback — 2026-11-08

- Branch: `feat/grapheme-first-provisional-fallback-20261108`, based on current `main` at `e351d7577378dd8927da66f6205f5ff5b63f145e`.
- Goal: when the hybrid parser cannot establish a complete Lao syllable, retain the best available sound hint for each recognized modern-Lao phonetic grapheme rather than leaving known consonants/vowel signs entirely silent.
- Updated `src/lao_ukrainian/grapheme_preview.py` and `web/engine.js` in parity. Unassigned core consonants now expose their registered initial IPA as `PROVISIONAL`; selected vowel signs expose conservative grapheme-level IPA hints. Position/value uncertainty is retained in warnings and unresolved-grapheme metadata.
- These hints do not establish onset/coda position, do not become supported phonemic IPA, and do not infer tone. Non-core Pali/Sanskrit/Khmu material remains without invented consonant values. IPA-to-Ukrainian adaptation still receives typed provisional segments; unknown markers remain visible.
- Example acceptance target: malformed `ກາລ` should expose `kaːl` as a provisional segmental hint and render `кал?`, not silently drop the known /l/ hint or pretend its syllable position is established.
- Added Python and browser regression assertions for unresolved consonant hints, context-dependent vowel hints and non-core consonant withholding.
- Status at documentation update: **PARTIAL / awaiting exact-head hosted CI**. No local checkout or local test execution was available through the GitHub connector workflow. Do not claim tests pass until the new PR-head Verify workflow completes.
- Linguistic boundary: this improves low-confidence rendering coverage, not phonetic accuracy. Per-grapheme hints are deliberately crude and may not equal the actual sound in context. Expert-adjudicated IPA gold remains required for accuracy claims.

### Exact-head verification — 2026-11-08

- Final implementation/test head: `2311be3712ef3f7af9f34b49b6fde835a38bc9b4`.
- Full Verify [#42524982973 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42524982973): 289 Python tests, 143 Node tests, 19 Chromium tests; IPA gold schema, repository data/evidence audit, external-G2P harness CLI, locked browser dependency install, build, generated-data reproducibility and built-page/relative-asset checks all passed.
- Exact-head deterministic profile benchmark [#42524982951 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42524982951), aggregate artifact [13635291111](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42524982951/artifacts/13635291111), report SHA-256 `5351af5ed545f68886a99f0e8d88c91fdbdf46c4df885d40e166b8a3b32cd241`.
- Dictionary-seeded 100-item comparator remained unchanged: hybrid 90/100 exact, CER 6.64%, 97% coverage; Neural 82/100 exact, 100% coverage. On the 97 shared-coverage items, hybrid 90 exact / CER 1.40%, Neural 81 exact / CER 5.79%. This is reference-relative, not independent expert gold; it does not validate the new fallback's linguistic accuracy.
- Hybrid mean latency in this run: 1.93 ms/input vs Neural 66.72 ms/input; hosted single-run diagnostic, not a guarantee. Zero runtime errors.
- The fallback now retains known /l/ in malformed `ກາລ` as a provisional segment and outputs `кал?`; unknown position remains marked. Unsupported standalone semivowel `ຽ` is deliberately not guessed.
- Engineering implementation status: **DONE_VERIFIED**. Linguistic accuracy of isolated grapheme hints remains **BLOCKED / evidence-limited** pending expert-adjudicated contextual IPA gold.


## Repository documentation and G2P inventory continuation — 2026-11-09

- Starting main HEAD: 819c2528b1c726adfd3062be89084fedce7ad84d. The user explicitly requested work on the single main branch; this continuation therefore made documentation commits directly to main and created no task branch.
- Added the confidence-gated engine/dataset inventory from PR #156 as docs/research/LAO-G2P-ENGINE-AND-DATASET-INVENTORY-2026-11-08.md. This ports the research report only; it does not merge PR #156 scripts, tests or workflows.
- Added the current state snapshot docs/audits/current/REPOSITORY-AND-DOCUMENTATION-CONTINUATION-2026-11-09.md; updated README.md, docs/README.md, docs/audits/README.md and docs/agents/codebase-map.md so users can discover the active hybrid, the comparative report, the current audit and the canonical documentation hierarchy.
- Reconciled current PR state: #156 is Draft/open and based directly on the starting main HEAD; its exact-head Verify #42576010011 (SUCCESS) applies to 0432a0a..., not to main. PR #148 is open, based on older c0d7218..., and reported non-mergeable; do not merge its documentation snapshot blindly. PRs #137–#147 remain untouched pending file-level stack reconciliation.
- Preserved the five external methodology references already recorded in AGENTS.md: unlazy, UI UX Pro Max, Superpowers, mattpocock/skills and Ponytail. No upstream code, skills, CLI, dataset, workflow or runtime dependency was imported.

### Task ledger

| Task | Status | Evidence / remaining acceptance |
|---|---|---|
| Current repository and documentation audit | DONE_VERIFIED (inspection and documentation) | Main tree, metadata, recent commits, branch heads, open PR summaries, changed-file lists and canonical docs inspected; see the 2026-11-09 audit. |
| Port additional Lao G2P engine/dataset research report | DONE_VERIFIED (documentation only) | Report copied from PR #156 branch; implementation remains on PR #156. |
| Update root and docs navigation / codebase map | DONE_VERIFIED (documentation) | README, docs index, audit index and codebase map point to current authority and report. |
| PR #148 documentation branch reconciliation | PARTIAL | Stale base and non-mergeable state; compare its full diff against current main before retarget/close. |
| PR #156 implementation reconciliation | PARTIAL | Overlaps benchmark scripts/workflows and canonical audit/handoff files with #137–#148; keep Draft until reconciled. |
| Exact-main-head Verify | BLOCKED / not observed | No PR-triggered workflow run was returned for exact main SHA 819c2528...; run Verify on current main or the next documentation commit and record the exact head. |
| Independent expert-adjudicated IPA gold | BLOCKED | 0 adjudicated records; requires rights-cleared source material, qualified independent annotation and adjudication. |
| Manual accessibility acceptance | PARTIAL | Screen-reader, physical-device, actual 200%/400% zoom and human visual review remain outstanding. |

### Verification boundary

- PR #156 exact-head Verify #42576010011 is SUCCESS with 293 Python, 143 Node and 19 Chromium tests plus its configured data/audit/build checks. It is not a mainline verification result.
- This connector-only session did not provide a local checkout or shell runtime. No local tests, benchmarks, Markdown link crawler, browser interaction or deployment smoke test were run or claimed.
- Research metrics are dictionary-reference concordance or text-domain stress/coverage, not independent phonetic accuracy. The production engine and linguistic registries were not changed.
- Readiness: research-ready engineering/evidence prototype; not linguistically release-ready.


### Final exact-head verification — 2026-11-09

- Final documentation HEAD: 38498099290ede1d8ddc208e64dfcb1315e54c8b on main.
- Exact-head Verify [#42577920085 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42577920085): 289 Python tests, 143 Node tests, 19 Chromium tests; independent IPA corpus structure validation, repository data/evidence audit, external-G2P harness syntax/CLI, clean locked npm ci, static build, generated-data reproducibility and built-page/relative-asset checks all passed.
- Local-path Markdown link scan: 0 missing targets across the seven changed Markdown files and the complete repository tree. External URLs and all heading anchors were not exhaustively checked.
- The earlier statement that no run was found for starting main SHA 819c2528 remains accurate; this final run verifies the successor documentation head 38498099.
- Engineering verification is complete for this documentation-only continuation. Independent expert IPA gold remains 0; manual accessibility and linguistic sign-off remain open.


## Hybrid grapheme coverage expansion — 2026-11-09

- Work continued directly on the requested single `main` branch. Starting code checkpoint for this pass: `2cde708339755228136ec1f6efd664f883d78f37`.
- Added five source-attested composite glide-vowel spellings to the canonical Lao vowel registry and Python/browser parser: `ເ◌ີຍ` /ɤːj/, `ໂ◌ຍ` /oːj/, `ແ◌ວ` /ɛːw/, `◌ອຍ` /ɔːj/, and `◌າຽ` /aːj/. Also added the medial short IA spelling `◌ັຽ` /iə̯/ to the existing `IA` category. The uncertain `ເ◌ີຽ` variant was deliberately not added because the cited reference flags it for checking.
- Added five established claims linked to existing source `SRC-ISHIDA-ORTHO-2026`; medial IA uses existing `CLM-LAO-VOWEL-IA-SHORT`. Updated canonical `data/lao/vowels.csv`, `src/lao_ukrainian/parser.py`, `web/engine.js`, generated `web/data.js`, shared vowel fixtures, Python/browser tests and vowel-template documentation.
- Added explicit passthrough handling for Lao ellipsis `ຯ` in Python and browser. Strengthened tests so all 83 assigned Unicode 18 Lao-block codepoints must have typed grapheme-role evidence or explicit orthographic/numeric passthrough in both runtimes.
- Source scope: Richard Ishida's Lao Orthography Notes (28-Apr-2026) documents the six composite forms/IPA and the context-sensitive role of U+0EBD; Unicode/W3C references continue to delimit Pali/Sanskrit, Khmu and structural signs. No invented IPA was added for out-of-profile graphemes.
- Code checkpoint exact-head Verify [#42579237724 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42579237724), head `523a21e8d2de34a0ba0b4df846c95d5b7d83d02d`: 292 Python tests, 146 Node tests and 19 Chromium tests passed. The workflow's configured data/evidence, external-G2P CLI, locked install, build, generated-data reproducibility and built-site checks also passed. This verifies the code checkpoint; later documentation-only commits require their own exact-head Verify.
- Temporary failed Verify runs during implementation were investigated: one exposed the AEW synthetic example's real labialized-onset ambiguity; another exposed a missing browser matcher branch for medial `◌ັຽ`. Both were corrected and the code checkpoint above passed. Do not count the earlier failures as passes.
- 100% coverage claim is deliberately bounded: 83/83 assigned codepoints have a typed role or passthrough, and valid input is rendered with explicit provisional/unknown handling. This is not 100% standalone IPA coverage or phonetic accuracy. Pali/Sanskrit and Khmu are recognized but remain outside modern-Lao phonology; U+0EC6 repetition expansion is deferred until lexical word/phrase scope can be resolved.
- Remaining research blocker: independent expert-adjudicated IPA gold remains 0 records. Manual accessibility QA also remains open.


### Final grapheme coverage verification — 2026-11-09

- Exact code/test head `dcc363bee42e3ed53c9b1c45c31b336e8483da06` passed Verify [#42579401059](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42579401059).
- Results: 292 Python tests passed; 146 Node/browser tests passed; 19 Chromium UI tests passed. Repository data/evidence and independent IPA gold schema audits passed; external G2P harness syntax/CLI passed; locked npm install, build, canonical browser-data generation, generated-artifact drift and built-page/relative-asset checks passed.
- All 83 assigned Lao Unicode 18 codepoints are asserted in both runtimes to have a typed grapheme role or explicit orthographic/numeric passthrough. Six added composite-vowel spellings have shared test coverage. Lao ellipsis is preserved as punctuation.
- No local shell run is claimed. Exact-head hosted CI is the verification evidence. Expert IPA gold remains 0 records; repetition-marker expansion and separate Pali/Khmu profiles remain deferred.


### Final documentation snapshot verification — 2026-11-09

- Documentation snapshot `d4d477edea541f6674353a3f459fe7f5032c40af` passed exact-head Verify [#42579520016 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42579520016): 292 Python, 146 Node, 19 Chromium; data/evidence audit, generated-data reproducibility, build and built-page checks all passed.
- The final follow-on commit contains only the audit/handoff evidence update; its own exact-head Verify is required before calling the repository's final HEAD fully verified.


## Lao G2P literature and benchmark protocol continuation — 2026-11-09

- Continued from current `main` after the grapheme coverage checkpoint. No runtime phonology, production adapter, benchmark predictions or generated browser assets were changed in this research-only continuation.
- Updated `data/evidence/sources.csv` with:
  - `SRC-HANSAKUNBUNTHEUNG-GRAPHONEME-2016`: O-COCOSDA 2016 many-to-many graphoneme alignment; paper reports 91.28% Lao word accuracy on its own dictionary. Exact data/split/tone/license/code details remain unverified.
  - `SRC-SIGMORPHON-2021-G2P` and `SRC-SIGMORPHON-2022-G2P`: official shared-task protocol sources; methodological references, not Lao test sets.
  - `SRC-CHARSUIG2P-2022`: multilingual ByT5 G2P; inspected source metadata shows a Lao WikiPron broad-IPA source TSV with Apache-2.0 metadata, but this does not establish that Lao is included in the trained/evaluated model.
- Updated `data/evidence/claims.csv` with evidence-gated candidate claims for graphoneme alignment, SIGMORPHON protocol adaptation and CharsiuG2P support uncertainty.
- Appended research findings and acceptance gates to `docs/research/LAO-G2P-ENGINE-AND-DATASET-INVENTORY-2026-11-08.md`.
- Research workspace created: [Undermind Lao G2P research](https://app.undermind.ai/projects/5603c8d1-3260-4f39-b0d5-8fd6ffa3a081). Durable memo: [benchmark and engine findings](https://app.undermind.ai/projects/5603c8d1-3260-4f39-b0d5-8fd6ffa3a081?path=%2Fresearch%2Fbenchmark-and-engine-findings-2026-11-09.md). Comprehensive literature search remains in progress: [Lao G2P engines and benchmark datasets](https://app.undermind.ai/projects/5603c8d1-3260-4f39-b0d5-8fd6ffa3a081?path=%2FLao%20G2P%20engines%20and%20benchmark%20datasets).
- Relevant research:
  - Hansakunbuntheung & Thatphithakkul report 91.28% Lao word accuracy for graphoneme alignment, DOI 10.1109/ICSDA.2016.7919010. This is a candidate result on their own dictionary, not independently reproduced.
  - SIGMORPHON 2022 defines 100-example, 1,000-example and cross-lingual-transfer conditions; Lao is not an official target language. Any Lao use must be labelled SIGMORPHON-inspired.
  - CharsiuG2P's repository has Lao WikiPron source metadata at inspected commit `0c929390759fb94f8ecdfc05cc0bc5f2ff2dc0f4`; actual Lao model coverage is not yet established.
  - Ueda (1994) supports a five-tone central Vientiane profile; LDC Babel documentation uses a six-tone analysis because low-tone phonemic status is disputed. Benchmark tone conventions must remain explicit.
- Existing engine inventory remains intact: MekongPhon Neural, Lao2IPA, Epitran, Transphone, LanguageNet/Phonetisaurus, orthography2ipa, Goruut, deterministic Vientiane/MekongPhon-reference profiles. Existing 100-word results are dictionary-reference concordance, not independent accuracy. Existing HVULao 1k results are coverage/stress only, not IPA accuracy.
- PR reconciliation: PR #156 is still open/draft and its branch has diverged from current main (93 ahead / 50 behind; merge base `819c2528...`). Its file list includes benchmark scripts/workflows and overlapping canonical audit/handoff files. Do not merge blindly. PR #148 and PRs #137–#147 remain open; no PR or branch was modified/closed in this pass.
- Task ledger:
  - DONE_VERIFIED: source registry entries and research claims added; research inventory addendum written.
  - PARTIAL: CharsiuG2P repository-level Lao source discovery; model language support and inference not yet verified.
  - BLOCKED: reproduce graphoneme paper result; original data/code/split and licensing details unavailable from inspected abstract.
  - TODO: design a SIGMORPHON-inspired Lao 100/1,000/transfer split, contingent on a truly held-out and rights-cleared test set.
  - BLOCKED: independent expert IPA gold remains 0 adjudicated records; issue #99 requires human annotators/adjudicator.
  - BLOCKED: production linguistic sign-off remains unavailable without independent expert evidence.
- GitHub commits created on `main` in this continuation:
  - `da04f984d751e3ec5be5c8d273c0ec8c8b94640a` — source registry additions.
  - `85dd6b29d1ddc9096c024aaf57f4eee344598ac8` — claim registry additions.
  - `7b96f3445c784d2d4f2887ed7f175d8e2968ee84` — research inventory addendum.
- Verification boundary: no local checkout/shell execution was available in this connector-only pass. No tests or benchmark were run here. A fresh exact-head Verify on the final main commit is still required before calling this continuation engineering-verified.
- Readiness: research-ready evidence/prototype; not linguistically release-ready.

### CharsiuG2P support audit correction — 2026-11-09

- A recursive Git tree inspection of `lingjzhu/CharsiuG2P` at `0c929390759fb94f8ecdfc05cc0bc5f2ff2dc0f4` found no Lao file under `data/train`, `data/dev` or `data/test`, and no Lao entry in its checked-in split inventories; Khmer is present. The earlier discovery of `sources/info/wikipron/lao_laoo_broad_info.txt` is source metadata only, not a Lao trained model or benchmark split.
- Corrected the evidence record: `SRC-CHARSUIG2P-2022` now records the negative support audit; `CLM-LAO-CHARSUIG2P-CANDIDATE` now states that this revision is not a trained/evaluated Lao baseline.
- Updated the research inventory and Undermind memo accordingly. CharsiuG2P is excluded from the current supervised Lao benchmark candidate list. A zero-shot probe, if attempted later, must be labelled exploratory.
- Additional commits:
  - `1d4ba48734fc057d28bbe6319ff427129b6c86cb` — correct CharsiuG2P source evidence.
  - `261ee8c11defb6be53c2ab362b9543374e38976d` — correct CharsiuG2P claim.
  - `6a7a919952a1645d958639f4617de4456d9ed7c7` — correct research inventory.

### Final research-correction verification and audit register update — 2026-11-09

- The CharsiuG2P negative support audit was verified in the complete recursive tree at pinned commit `0c929390759fb94f8ecdfc05cc0bc5f2ff2dc0f4`: no Lao `data/train`, `data/dev` or `data/test` file exists; Khmer is present. Source and claim registry wording was corrected accordingly.
- Updated current audit register `docs/audits/current/REPOSITORY-AND-DOCUMENTATION-CONTINUATION-2026-11-09.md` with the new research sources, task statuses and acceptance blockers.
- Exact-head Verify [#42582093631 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42582093631) passed on correction commit `5edc7e1bd25d971dca2aa67d0bf1915b733a31ae`: 292 Python tests, 146 Node/browser-engine tests and 19 Chromium tests; IPA gold schema, repository data/evidence audit, external-G2P CLI, locked npm install, browser tests, build, generated data drift/reproducibility and built-page/relative-asset checks all passed.
- The current audit register was then updated in commit `731300c66984a1441b223fa5dedeb369703a0004`. This is a later documentation-only commit and needs its own exact-head Verify.
- No local shell execution is claimed. PR #156 remains open/draft and divergent; PR #148 and PRs #137–#147 remain untouched. No PR was merged or closed.

### Final audit and repository checkpoint — 2026-11-09

- Updated the current audit register with exact-head verification evidence for research checkpoint `7f4f8a61f73c5508b21276ac43ce9cfaec330b0c`.
- Verify [#42582196430 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42582196430) on that checkpoint passed 292 Python, 146 Node and 19 Chromium tests plus the configured IPA-gold schema, data/evidence audit, external-G2P CLI, locked install, build, generated-data drift and built-page checks.
- Audit-register commit: `bc75d91554565cf86348749787528414ae9a0ac6`.
- This handoff update is the final documentation change in the continuation. The resulting main HEAD must be exact-head verified before closing this handoff.

### Final main HEAD and verification closure — 2026-11-09

- Final research-continuation commit: `6a832f91a04f079add1e18797a1bfd93a36a42d2` on `main`.
- Exact-head Verify [#42582308449 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42582308449) passed on that commit: 292 Python tests, 146 Node/browser-engine tests, 19 Chromium UI tests; IPA-gold schema, repository data/evidence audit, external-G2P syntax/CLI, clean locked npm install, browser tests, build, generated-data reproducibility/drift and built-page/relative-asset checks all passed.
- No runtime code, phonology rules, target adapter, canonical Lao parser data, generated browser data or benchmark output changed in this research continuation. No local shell test is claimed.
- Final status: research-ready engineering/evidence prototype; not linguistically release-ready. Remaining blockers: independent expert-adjudicated IPA gold (0 records), graphoneme paper reproduction/data rights, SIGMORPHON-inspired held-out Lao split, and human linguistic sign-off. PR #156 remains open/draft and divergent; other open PRs were left untouched.

## No-audio written-evidence continuation — 2026-11-09

- User cannot provide audio. The continuation therefore uses primary written descriptions, published IPA examples, attributed lexical resources, and deterministic text-only tests. No audio or acoustic accuracy is claimed.
- Dedicated branch: research/written-evidence-phonology-2026-11-09, based on main 4570c5ff4733476601e02c791517ac36944d6a46.
- Draft PR #157: https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/157. No merge performed.
- Added written sources and claims: Osatananda 1997, Phissamay et al. 2007, LaoNLP 2022, MIT Lao-English dictionary notice, Kaikki/Wiktextract, Wiktionary lo-pron, Lew 2014, Lao dialect LSP 2015, Enfield 2020, Davis 2015, Sengsoulin 2009, Yanagimura 2011 and WikiPron 2020.
- Added the published LaoNLP segmentation example ພາສາລາວໃນປັດຈຸບັນ -> ພາ | ສາ | ລາວ | ໃນ | ປັດ | ຈຸ | ບັນ to Python and browser regression tests.
- The first PR branch head 47d63361ec22a60bf2fb6e3fd6a4f682c86d7fdc passed Verify #42583598265: 293 Python, 147 Node/browser-engine and 19 Chromium tests. All checks passed. This is before later documentation/evidence-only commits; a fresh exact-head run is required.
- No runtime phonology, IPA rules, target adaptation, or generated browser data were changed. No source dictionary was copied into production.
- Enfield's wider C0V0 minor-syllable model is not generalized to Vientiane because his sample scope differs from Ueda's central Vientiane profile. Current potential-minor-open-A behavior remains conservative.
- Osatananda's underlying lexical-tone analysis, Enfield's feet, Davis's historical ຣ, Sengsoulin's Indic loans, and Yanagimura's contextual tone effects are documented as scope limits and future lexical/phrase-level work, not silently converted into unsupported rules.
- LaoNLP package code is Apache-2.0; its bundled Lao-English dictionary has a separate MIT notice. Kaikki/Wiktionary material requires CC BY-SA/GFDL attribution/share-alike; Wiktextract includes programmatically generated pronunciations, so entries are not uniform independent gold. WikiPron Lao coverage is unverified.
- Remaining feasible next tasks: exact-head CI; inspect and potentially use the MIT LaoNLP lexical dictionary for segmentation only; classify Kaikki/Wiktionary IPA provenance; investigate documented lexeme-specific ຣ and Indic-loan exceptions. Do not claim acoustic accuracy or promote generated pronunciation data as expert gold.

### Final written-evidence continuation checkpoint

- Final code/test checkpoint before audit close: `cc05c0d40954d14fd84c6a716918b3755c1436df`.
- Exact-head Verify [#42583884292 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42583884292): 293 Python, 147 Node/browser-engine and 19 Chromium tests passed; data/evidence audit, IPA-gold schema, external-G2P harness, locked install, build, generated-data drift and built-page checks passed.
- Audit-register update commit: `b81e509f8c6f36d7a0f48fc988ce30a204644160`.
- This handoff update is the last documentation change; exact-head Verify for the resulting branch head is still required.

### Lexical resource inspection handoff

- Added the BSD-style Lao-Dictionary word list as `SRC-LAONLP-WORDLIST-BSD-2013`. Its own header says it was created for word wrapping and compounds are mostly reduced to parts; it has no IPA. It may be evaluated as a lexical hint list, not as word-boundary gold.
- Added a separate claim and inventory/audit notes for that word list.
- The distinct 2.73 MB LaoNLP `lao-eng-dictionary.csv` has a separate MIT notice, but its body/schema could not be inspected: the GitHub contents endpoint did not return the oversized body, and Firecrawl had no credits. Do not import it until a full reproducible fetch and schema review are available.
- No dictionary or word list was copied into production. The PR remains draft pending exact-head CI.


### Soft lexical-boundary hint prototype — 2026-11-09

- User approved continuing with written evidence only; audio is not available and is not a prerequisite for text-only engineering.
- Fetched the complete 77,274-character LaoNLP BSD word list (11,208 non-comment entries in the inspected snapshot; upstream blob SHA-1 `ca5346a1971a7712ac3c50988140c376859174e3`) and retained its original header/attribution in `data/lao/lexical-hints/Lao-Dictionary.txt`.
- Added `src/lao_ukrainian/lexical_hints.py`, an optional diagnostic that reports all multi-syllable orthographic list matches with offsets and `SOFT_HINT_ONLY` authority. It retains overlaps and does not select word boundaries or feed the production parser, IPA/G2P, Ukrainian target adapter or browser engine.
- Added focused tests; exact-head Verify must confirm the final commit before marking the code batch DONE_VERIFIED.
- The source's own header says it was created for word wrapping and compounds were mostly reduced to parts. Thus the hint list is not a lexical segmentation gold corpus; false positives and incomplete compound coverage are expected.
- The separate 2.73 MB MIT `lao-eng-dictionary.csv` still cannot be inspected because the connected GitHub file endpoint returns an empty body even for line-range requests and the raw-file fetch rejects the oversized response. Keep it BLOCKED and out of runtime until a complete fetch, schema and provenance audit are available.


### Exact-head CI status for lexical hint prototype

- Current branch HEAD before this note: `c67a0b17f917f2c718044757ea6d6904b0db1e4d`.
- Added `research/**` to the Verify workflow push branches so research branches are covered. Connector ref updates still did not dispatch a run; exact-head `fetch_commit_workflow_runs` returned no runs. No workflow-dispatch tool is available in this session.
- Five isolated behavioral checks of the helper passed, but this is not a repository test run. The code batch remains PARTIAL pending exact-head GitHub Actions Verify.


### Exact-head verification result — lexical hint prototype

- Code head `4637aeabd2d2d8b317ccdfe736f8185c9dcad966` passed Verify [#42585140497 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42585140497): 298 Python tests, 147 Node/browser-engine tests, 19 Chromium UI tests; schema, data/evidence audit, external-G2P harness, locked install, build, generated-data reproducibility/drift and built-page checks passed.
- Deterministic MekongPhon profile benchmark [#42585140448 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42585140448); no runtime errors, comparative results remain non-independent reference concordance.
- The new lexical-hint helper and list are code-verified; no runtime phonology or browser artifacts changed. The separate 2.73 MB MIT CSV remains blocked pending full body/schema retrieval.
- This handoff update is documentation-only and requires a fresh exact-head Verify.


## Mainline continuation — PR #157 integration and documentation reconciliation (2026-11-09)

### Mainline integration

- User requested that this continuation work on the single `main` branch. No new working branch was created.
- Starting main HEAD: `4570c5ff4733476601e02c791517ac36944d6a46`.
- Inspected PR #157's complete 24-commit / 12-file diff. It was based directly on that exact main HEAD, GitHub reported it mergeable, and its exact PR head `c35358228dfe55c7ba2265b78ace2b05e4aab1de` passed Verify #42585426225 and deterministic-profile benchmark #42585426230.
- Marked PR #157 ready and merged it to main. Merge commit: `b5a3ea58481152196498d74eebee1c009f445046`; first parent is the inspected main baseline and second parent is the verified PR head.
- Exact main merge-head Verify [#42586199813 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42586199813): 298 Python, 147 Node/browser-engine and 19 Chromium UI tests; IPA-gold schema, repository data/evidence audit, external-G2P harness syntax/CLI, locked install, build, generated-data reproducibility/drift and built-page/relative-asset checks all passed.

### Integrated implementation and evidence boundaries

- Registered the additional written phonology, dialect, syllabification, lexical-history and pronunciation-resource sources/claims with explicit scope and provenance.
- Added the published LaoNLP syllabification example to Python and browser regression tests. It verifies structural segmentation parity, not lexical segmentation or IPA gold.
- Added the attributed 11,208-entry LaoNLP BSD-style orthographic list under `data/lao/lexical-hints/`, retaining its original notice and documenting that it was made for word wrapping and compounds were mostly reduced to parts.
- Added `src/lao_ukrainian/lexical_hints.py` as an optional diagnostic. It preserves overlapping multi-syllable matches and labels them `SOFT_HINT_ONLY`; it does not select word boundaries, feed IPA, change Ukrainian output, run in the production parser, or enter the browser bundle.
- The separate 2.73 MB MIT `lao-eng-dictionary.csv` remains excluded: full body and schema are not reproducibly available in the inspected environment. Do not infer its fields or use it until the file is inspected.
- No source phonology rules, production G2P path, Ukrainian target adapter or generated browser data were changed by PR #157.

### Upstream methodology refresh

The five supplied repositories were rechecked against current upstream `main` and their root `LICENSE` files. All inspected root licenses are MIT at the pinned snapshots; this does not cover separately licensed assets/data.

| Reference | Inspected upstream commit | Project practice retained |
|---|---|---|
| [Unlazy](https://github.com/Leonxlnx/unlazy/tree/16671491f6679ad9378f52604d3bc2415b4120c7) | `16671491f6679ad9378f52604d3bc2415b4120c7` | Acceptance ledger, observable gates, evidence review and re-verification; no checker/hook runtime copied. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/4f2dbb67e64969a9a30ab00742f2d55d66ddec2b) | `4f2dbb67e64969a9a30ab00742f2d55d66ddec2b` | Web accessibility, semantic controls, keyboard/focus, contrast, responsive layout and reduced motion; no CLI/data/token system imported. |
| [Superpowers](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7) | `22f0b463e7a5e579904dd6211a520321035526f7` | Test-first development, systematic debugging, review and verification-before-completion. |
| [Matt Pocock Skills](https://github.com/mattpocock/skills/tree/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d) | `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d` | Composable instructions, deep modules, explicit interfaces, behavioral tests and source-backed research. |
| [Ponytail](https://github.com/DietrichGebert/ponytail/tree/96608e078b2d5ea607c5c3b8b5a54d1c1fba6846) | `96608e078b2d5ea607c5c3b8b5a54d1c1fba6846` | Whole-flow tracing, connected-caller review, trust-boundary/data-integrity checks and residual-risk reporting. |

No upstream source code, skills, CLI, datasets, assets, hooks, workflows or runtime dependencies were copied or installed. The detailed local policy is in `AGENTS.md`.

### PR and branch disposition

- #157: merged; no branch deletion or force-push.
- #156: Draft/open and currently non-mergeable; keep separate pending file-level reconciliation with #137–#148 benchmark scripts/workflows.
- #148: open/non-mergeable stale documentation branch; do not merge its older snapshot over current main.
- #145: open/non-mergeable neural-first proposal; conflicts with the deterministic hybrid direction already adopted on main.
- #146: Draft/open/non-mergeable. #147: Draft/open/mergeable but stacked on the #146 profile/benchmark work; do not merge independently.
- #137–#142: remain open and untouched; mixed mergeability, older stacked engine/benchmark/fallback/target changes. Reconcile each full diff and dependencies before any future action.
- #149–#155 (excluding #156): already merged and present on main.

### Current task ledger

| Task | Status | Acceptance / blocker |
|---|---|---|
| Integrate the written-evidence and lexical-hint PR on requested mainline | DONE_VERIFIED | PR #157 merged as `b5a3ea5...`; exact-main Verify #42586199813 SUCCESS. |
| Verify published LaoNLP syllabification example in Python/browser | DONE_VERIFIED (structural fixture) | Covered by exact-main Verify; not lexical segmentation or pronunciation gold. |
| Keep lexical hint matcher outside production parsing/G2P/target/browser | DONE_VERIFIED | Code path and tests reviewed; helper is diagnostic-only. |
| Revalidate the five methodology repositories and root licenses | DONE_VERIFIED (snapshot review) | Exact commits and root MIT notices recorded; no third-party assets/data rights inferred. |
| Reconcile PR #148 and #156 implementation stacks | PARTIAL | Both remain open/non-mergeable; need full file-level diff/dependency reconciliation. |
| Resolve neural-first PR #145 against adopted hybrid architecture | DEFERRED | Current main already uses hybrid; PR #145 is a competing proposal, not an adopted requirement. |
| Inspect separate 2.73 MB Lao-English MIT CSV | BLOCKED | Complete body/schema unavailable; acceptance requires reproducible full fetch, schema/field provenance review and separate-use decision. |
| Classify Kaikki/Wiktionary IPA provenance | TODO | Separate explicit human entries from Lua-generated outputs with per-entry source/dialect metadata before diagnostic use. |
| Independent expert-adjudicated IPA gold | BLOCKED | 0 records; requires rights-cleared material, qualified independent annotators and adjudication. |
| Manual accessibility acceptance | PARTIAL | Screen readers, physical devices, actual 200%/400% zoom and human visual/contrast review not performed. |
| Linguistic production sign-off | BLOCKED | No independent gold or qualified specialist acceptance; engineering CI cannot close this gate. |

### Execution limits

- All GitHub repository inspection, merge, and verification evidence above is remote/hosted. No local checkout, shell command, local test run or local browser session is claimed.
- The exact merge-head Verify is authoritative for the merged code state. A subsequent documentation-only commit must receive its own exact-head Verify before this handoff can be considered current.
- Readiness remains an engineering-verified research prototype, not a linguistically validated production release.

## Documentation refresh closeout — 2026-11-09

- Documentation reconciliation batch: `416e1c0e5bc4a984a78b32e98cc309432c7abdd6`; it updated the project agent instructions, root README, documentation index, audit index, codebase map, current continuation audit and this canonical handoff.
- Exact-head Verify [#42586638191 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42586638191) on that commit: 298 Python, 147 Node/browser-engine and 19 Chromium UI tests; all configured schema, data/evidence, external-G2P harness, locked install, build, generated-data reproducibility and built-page checks passed.
- Markdown local-target integrity scan across the seven updated Markdown files and all 208 repository tree entries: 0 missing local file targets. External URLs and all heading anchors were not exhaustively crawled.
- PR #148/#156/#145/#146/#147 and the older #137–#142 stack were compared against main. They remain untouched because they are divergent/stale, stacked, conflicting with the adopted hybrid, or overlap current mainline changes. Exact ahead/behind counts and changed-file scope are recorded in the current continuation audit.
- GitHub Pages deployment for PR #157's merge commit succeeded in run #42586199760. The later documentation refresh changes no generated browser assets.
- Final readiness remains research-ready engineering prototype, not linguistically release-ready. Independent expert IPA gold is 0; manual accessibility acceptance is partial.

## Completion register and glossary synchronization — 2026-11-09

- Updated `GLOSSARY.md` with explicit definitions for orthographic lexical hints and `SOFT_HINT_ONLY`.
- Updated the existing linguistic completion register in place with evidence-backed statuses for written-source registration, the LaoNLP structural fixture and the diagnostic-only lexical-hint matcher; preserved the unresolved lexical-segmentation, MIT CSV, Kaikki provenance and independent IPA-gold blockers.
- Exact-head Verify [#42587148792 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42587148792) on commit `114c64bfd4222b0ad19283919d7cacdab7399a85`: 298 Python, 147 Node/browser-engine and 19 Chromium UI tests; all configured schema, data/evidence, harness, locked install, build, generated-artifact and built-page checks passed.


## Selective PR #156 benchmark continuation — 2026-11-09

PR #156 is not merged because its 93-commit branch is 92 commits behind current main and overlaps workflow/audit history. The first port batch integrates a typed IPA confidence gate into the 100-word, deterministic-profile and HVULao 1k benchmark scripts; `PROVISIONAL` grapheme hints are excluded from IPA scoring while remaining available as rendering diagnostics. Exact-head verification and remaining external comparator integration are pending.


## Final benchmark continuation and handoff — 2026-11-09

The benchmark implementation was verified on `5a17d25e732ca78feae15ff67b5e6774060a9779`; subsequent commits only finalized documentation, registers and handoff. PR #156 was closed as superseded after selective integration; no merge or branch deletion.

- Shared IPA confidence gate excludes `PROVISIONAL` grapheme previews from IPA accuracy metrics while preserving separate Ukrainian-rendering coverage.
- Pinned Epitran, orthography2ipa, Transphone and Phonetisaurus comparators run through the aggregate-only workflow. Runtime-error guard and its regression tests are in main.
- Exact-head Verify #42592337943: 304 Python, 147 Node/browser and 19 Chromium tests; all configured schema, evidence, build, generated-data reproducibility and built-page checks passed.
- External comparator workflow #42592337944 and deterministic-profile workflow #42591871633 passed. Mainline HVULao 1k replay #42591871473 passed with aggregate artifact #13662725834: hybrid 346/1,000 IPA-complete sentences (34.6%), 100% Ukrainian rendering, 94.21% syllable IPA coverage; Neural 934/1,000 (93.4%); zero runtime errors.
- Current 100-word hybrid: 85/100 exact, 14.45% CER, 91% typed IPA coverage, 100% Ukrainian rendering. Nine provisional hint units and nine unknown-marker units are not IPA-verified.
- Independent expert-adjudicated IPA gold remains 0. MekongPhon results are dictionary-seeded concordance; HVULao is a text-domain completeness test without IPA references. No external engine is promoted and production runtime/phonology was not changed.
- Readiness: research-ready engineering prototype, not linguistically release-ready. Remaining blockers are independent expert IPA gold, acoustic/prosodic validation, evidence-limited lexical segmentation, Kaikki per-entry IPA provenance, and the uninspected 2.73 MB MIT dictionary CSV schema/content.


## Lao lexical-source and Wiktionary provenance continuation — 2026-11-09

The earlier blocked inspection of the LaoNLP MIT dictionary is now complete. The file was retrieved at immutable upstream commit `a914f64e38ff24d67d32e37db40dad5c368ea602` (blob SHA-1 `ded14c7770becfd5c6946c6c1ce75a7dfc4d564c`) and its distinct 2015 MIT notice was read. A quote-aware CSV parse verified fields `ID,LaoWord,English,Pronunciation,Type` and 51,257 records after the first header: 21 exact repeated headers, 3 malformed header-like rows, 3 ID-only rows, 35,078 distinct non-header LaoWord forms, 11,195 forms with multiple rows, 36 non-header blank Type values and 7 blank Pronunciation values (3 ID-only). The Pronunciation field contains Latin romanization, not IPA; the list also mixes lexical items and phrases. The raw CSV is excluded; a filtered 34,937-entry Lao-only derivative with the full MIT notice is present solely for the optional SOFT_HINT_ONLY diagnostic matcher. It is not production data, IPA or word-boundary gold.

The Kaikki/Wiktionary provenance investigation reached a sample-level result. Four exact Wiktionary page revisions—`ກະດານ` (66396667), `ການແປ` (66459544), `ຂໍກະແຈ` (68829138), and `ຝົນ` (85069045)—use `{{lo-pron}}` in their source pronunciation section. Their displayed IPA is generated by the Lua-backed template. Kaikki's 2026-10-30 Lao snapshot is based on the 2026-10-01 English Wiktionary dump and reports 2,378 word forms, but its processed `sounds` objects do not preserve template invocation provenance. This proves that generated IPA is present, not that all entries are generated. Corpus-wide classification remains PARTIAL until original page wikitext/revisions and exact `lo-pron`/Lua modules are pinned and audited.

| Task | Updated status | Remaining acceptance |
|---|---|---|
| `LAO-LAONLP-MIT-CSV-001` | DONE_VERIFIED (inspection; excluded) | No runtime import. A separate filtered lexical-hint experiment would need boundary evaluation. |
| `LAO-KAIKKI-IPA-PROVENANCE-001` | PARTIAL | Audit all selected IPA-bearing page revisions against the exact template/module revisions; preserve Vientiane/Luang Prabang labels. |
| `LAO-LEXICAL-SEGMENTATION-001` | PARTIAL | Independent contextual word-boundary gold and evaluation remain absent. |
| `LAO-IPA-GOLD-001` | BLOCKED | Two independent qualified annotators, a third adjudicator, rights-cleared items and frozen conventions remain external dependencies. |

No runtime code, canonical phonological data, generated browser data or production G2P behavior changed in this evidence-only continuation. Readiness remains research-ready engineering prototype, not linguistically release-ready.


### Reproducible LaoNLP dictionary audit tooling — 2026-11-09

Added `scripts/audit_laonlp_dictionary.py` and `tests/test_audit_laonlp_dictionary.py`. The utility is standard-library-only, does not fetch or bundle the third-party dataset, optionally verifies the immutable Git blob SHA-1, and reports quote-aware CSV structure and quality counts. Its acceptance is software-contract reproducibility only; it does not upgrade the source dictionary into IPA or word-boundary gold. Exact-head Verify is required before marking the utility DONE_VERIFIED.


### LaoNLP MIT dictionary: diagnostic-only filtered hint list — 2026-11-09

Added `data/lao/lexical-hints/LaoNLP-MIT-LaoWord.txt`, a 34,937-entry derivative of the upstream MIT dictionary. Only the LaoWord field is retained; forms are NFC-normalized, deduplicated, and filtered to strings composed entirely of Lao-block code points. The original MIT notice is embedded verbatim with comment prefixes. This file is an optional lexical-hint source for the existing matcher only; it is not auto-loaded, does not select boundaries, and does not feed the phonology/IPA/target pipeline. The focused tests assert the count, filter, known spelling and hint match. Exact-head Verify #42597327636 passed with 309 Python, 147 Node/browser and 19 Chromium tests; status is DONE_VERIFIED for the diagnostic-only software contract. Lexical accuracy and contextual word-boundary correctness remain unvalidated.


The first exact-head run after adding the MIT-derived hint list exposed a test-only defect: the new test referenced an undefined ROOT constant. The test was corrected to resolve the repository root from `__file__`; the production matcher and dataset were not implicated. Re-run exact-head Verify before marking the new list complete.


A follow-up code review caught that the first audit-script implementation compared a plain content SHA-1 with a Git blob SHA-1. This was corrected to hash the canonical Git object header plus file bytes, and a regression test now verifies successful matching against a computed Git blob object hash as well as fail-closed mismatch behavior. Re-run exact-head Verify before marking the audit utility complete.


The first Git-blob hash correction itself contained an over-escaped NUL literal; the implementation now constructs the canonical Git object prefix with an explicit zero byte, and the regression test uses the same byte-level Git object format. This correction is covered by the next exact-head run.


### Exact-head closeout for LaoNLP lexical-hint derivative — 2026-11-09

- Final implementation commit `6bb35ecd9de85547498e6895361ff69b19e47678` includes the filtered 34,937-entry MIT-derived list, license notice, regression tests, offline audit utility, and a correct Git blob SHA-1 verifier.
- Verify [#42597327636 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42597327636): 309 Python, 147 Node/browser, 19 Chromium; schema, data/evidence, external harness, locked dependencies, build, generated-data drift and built-page checks passed.
- The initial dataset-test run #42596900066 failed only because the new test referenced undefined `ROOT`; fixed in the following commit. A subsequent review caught and fixed an incorrect plain-SHA versus Git-blob-SHA comparison; the final suite includes a positive Git object hash test.
- The optional helper and new file remain outside production analysis. All hints retain `SOFT_HINT_ONLY`; no lexical boundary is asserted and no IPA/G2P or Ukrainian rendering is affected.


## Provenance follow-up — raw Wiktionary source and corrected LaoNLP counts (2026-11-09)

The four Wiktionary sample items have now been verified from raw source wikitext at exact revisions: ກະດານ 66396667 (`{{lo-pron|ກະ-ດານ}}`), ການແປ 66459544 (`{{lo-pron|ການ-ແປ}}`), ຂໍກະແຈ 68829138 (`{{lo-pron|ຂໍ-ກະ-ແຈ}}`), and ຝົນ 85069045 (`{{lo-pron}}`). Pinned generator: Module:lo-pron oldid 88555975 (2025-12-13T03:19:42Z); wrapper Template:lo-pron oldid 79053402 (2024-04-27T13:31:09Z); documentation oldid 76254409. The Lua module maps graphemes to segmental IPA and separate Vientiane/Luang Prabang tone patterns. Thus these four IPA records are template-generated, not manually entered. This is sample evidence only, not a corpus-wide estimate. Full corpus provenance still needs per-item original wikitext and all relevant dependency revision pins.

Correction to previous CSV shorthand: 51,257 LaoNLP records comprise 21 exact repeated headers, 3 malformed header-like rows, and 3 ID-only rows. There are 35,078 distinct non-header LaoWord forms, 11,195 repeated forms, 36 non-header blank Type values, and 7 blank Pronunciation values (3 ID-only). The previous statement “24 repeated headers” is replaced by this breakdown. The CSV remains excluded because Pronunciation is Latin romanization, and it is unsuitable as word-boundary gold.

No production code, IPA tables, canonical browser data or generated artifacts were changed. Readiness remains research-ready engineering prototype, not linguistically release-ready.


### LaoNLP audit utility precision follow-up

The offline audit utility now reports exact repeated headers separately from malformed header-like rows (e.g. the historical `Pronuciation` spelling and blank LaoWord header cell). It retains the existing `repeated_header_rows` field for exact repeats and adds `malformed_header_like_rows` and `header_like_rows_total`. Regression tests cover the distinction, ID-only placeholders and usable-row counts. This makes the utility's output match the source-level audit instead of conflating malformed header variants with exact copies.


## Final source-provenance and PR-stack reconciliation — 2026-11-09

- Main SHA: 1c0ad1a5ac4455830f87a177b13f6ddbb3d0de31.
- Exact-head Verify: #42611861847 — SUCCESS, 316 Python / 147 Node-browser / 19 Chromium; all configured repository gates passed.
- LaoNLP MIT CSV: inspected at pinned source commit/blob; 21 exact repeated headers, 3 malformed header-like rows, 3 ID-only rows; 35,078 distinct non-header LaoWord forms; 36 blank Type values; 7 blank Pronunciation values. Pronunciation is romanization, not IPA. The raw CSV is not bundled; its filtered 34,937-entry Lao-only derivative with full notice is available only as an optional SOFT_HINT_ONLY lexical hint.
- Wiktionary: four exact page revisions and pinned lo-pron module/template revisions prove generated IPA in those four sample entries. Whole-corpus Kaikki provenance remains PARTIAL.
- PRs: #156, #146 and #147 closed unmerged as superseded after their relevant code/benchmark work was selectively ported and verified on main; their branches remain intact. #148 and #145 remain open and unmerged; #137–#142 were left untouched.
- Audit utility correction: exact repeated headers are now distinguished from malformed header-like rows; tests cover both classes. Two interim exact-head failures were fixed; final Verify is green.
- Readiness: research-ready engineering prototype, not linguistically release-ready. Gold IPA 0; manual accessibility PARTIAL; lexical segmentation PARTIAL; whole-corpus Wiktionary provenance PARTIAL.


### PR #148 closeout — 2026-11-09

The stale seven-file documentation PR was reconciled against current main. README, audit index, validation, codebase map and handoff content were superseded by newer mainline documentation. Its only useful remaining change, the UI UX Pro Max upstream methodology pin at 4f2dbb67e64969a9a30ab00742f2d55d66ddec2b, was selectively ported to AGENTS.md (commit 5666766a71855929a9f179a95c9587249d81de6f). PR #148 was closed unmerged; its branch was preserved.


### Older stacked PR closeout — 2026-11-09

PRs #137, #138, #139, #140, #141 and #142 were closed unmerged after reconciliation against current main. All changed file paths are present on main; representative checks found some diagnostic/test files byte-identical and other core paths superseded by newer accepted implementations. Individual PR comments record the evidence and disposition. All six head branches are preserved; none was force-pushed or deleted. PR #145 remains open and unmerged because its neural-first architecture conflicts with the adopted hybrid-deterministic production pipeline and is not approved for integration.


### Kaikki provenance sample expansion — 2026-11-09

The postprocessed Kaikki Lao JSONL was parsed as 2,751 records, 2,378 unique words and 2,320 unique IPA-bearing forms. Its 5,392 IPA values include 2,695 Vientiane-labelled, 2,695 Luang Prabang-labelled and two unlabelled values. A deterministic 100-form sample was selected by ascending 32-bit FNV-1a over Unicode code points. MediaWiki API source revisions for all 100 titles were on or before the 2026-10-01 dump date; all 100 raw page wikitexts directly invoke lo-pron. The manifest is data/evidence/kaikki_lao_ipa_provenance_sample_2026-11-09.csv. This proves generated template provenance for the sample, not exclusive provenance of every normalized sound record: Kaikki documents additional-source merging and drops template/source metadata. The whole-corpus task remains PARTIAL.


## Exact-head continuation — 2026-11-09 (main d6591f2e)

**Current main:** `d6591f2e49ebf84f48c2fc705e33846c30c2e724`.

**Exact-head Verify:** [#42614988384 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42614988384). The exact-head job log records 318 Python, 147 Node/browser-engine and 19 Chromium UI tests; all configured repository gates completed successfully.

**Kaikki provenance sample independently checked:** the 100-row manifest was fetched from main and its FNV-1a code-point hashes recomputed. The exact 100 MediaWiki revisions were retrieved in two API batches. All 100 page titles, page IDs, revision IDs, timestamps and source-text lengths matched the manifest; all 100 revisions predate the 2026-10-01 Kaikki extraction dump; and all 100 Lao language sections contain a direct `{{lo-pron}}` call. Three pages also use `lo-pronoun`; one page has a separate `{{IPA}}` template in its Khmu section, not its Lao section. The test `tests/test_kaikki_provenance_manifest.py` now checks each manifest FNV value against the Unicode code points of its word, not merely monotonic ordering. This strengthens the sample's reproducibility, but does not resolve source provenance for every Kaikki sound value or additional-source merges. Keep `LAO-KAIKKI-IPA-PROVENANCE-001` PARTIAL.

**MekongPhon benchmark schema v5:** model revisions and both `model.safetensors` SHA-256 digests are pinned and checked before inference. The 6,219 training rows contain 6,216 unique forms; the 100 held-out rows are disjoint, giving 6,316 unique forms total. The paper reports 6,039 seed-lexicon entries, a 277-form discrepancy. More importantly, the held-out lexicon also generated validation sentences used for checkpoint selection, so the word-level comparison is not independent of model-selection vocabulary. The paper's 13,442-sentence test split is absent from the pinned repository snapshot. The benchmark is therefore a reproducible diagnostic comparison, not an independent expert accuracy claim.

Run [#42599911886 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42599911886) completed schema-v5 comparison (code head `5fc98d0e46a2dce4f5b8b5f793ad2f1a28d9f249`; subsequent commits did not change the benchmark implementation). Results on the 100-word reference split: ClippyFirst segmental CER 14.45% at 91% coverage; Lao2IPA 8.97% at 100%; MekongPhon neural 6.64% at 100%. Tonal CER: ClippyFirst 34.06% at 86% coverage; Lao2IPA 11.97% at 100%; MekongPhon neural 8.29% at 100%. These are seed-lexicon concordance metrics with the model-selection caveat above, not independent phonetic accuracy. Word-final coda and word-level `ː` marker counts are secondary diagnostics only; syllable-aligned vowel length and boundaries remain unscorable without annotated references.

At this checkpoint the only open PR is #145, the neural-first proposal. It remains unmerged because the repository's adopted default is hybrid-deterministic; no architecture switch was made. The repository remains research-ready as an engineering prototype, not linguistically release-ready: independent adjudicated IPA gold is 0, lexical boundary gold is absent, whole-corpus Kaikki source provenance is unresolved, and manual accessibility QA remains partial.


## LaoNLP audit precision and Wiktionary dependency pins — 2026-11-09

**Current main:** `dd0a22857b126a00404350dc59be7bb99ab83334`.

**Exact-head Verify:** [#42635460479 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42635460479): 319 Python, 147 Node/browser-engine and 19 Chromium UI tests; configured IPA-gold schema, repository evidence, external-G2P harness, locked dependencies, build, generated-data reproducibility and built-page/asset checks all passed.

The LaoNLP offline audit utility had one small count bug: malformed-width CSV records were skipped during field analysis but still included in `usable_records`. The count now subtracts malformed-width rows. The new regression test initially failed because its Python fixture contained literal backslash-n sequences rather than line breaks; the fixture was corrected in the next commit, and the final exact-head run is green. This failure was in the test fixture, not in the pinned source CSV or production phonology.

For `Module:lo-pron` oldid 88555975, direct dependencies were read from its raw source and pinned to the latest revisions at or before the Kaikki dump cutoff (2026-10-01): `Module:headword/data` 92964027, `Module:languages` 92737865, `Module:rhymes` 92718307, `Module:IPA` 92723663, and `Module:utilities` 88907870. First-level data modules are `Module:rhymes/data` 91981018, `Module:IPA/data` 91333763, and `Module:IPA/data/symbols` 91727113. These revisions and timestamps are in `data/evidence/sources.csv`. The transitive dependency closure of `Module:IPA` and `Module:rhymes` (including formatting, qualifier, syllable, parameter and TemplateStyles modules) is not fully pinned. Do not claim fully reproducible template execution until that closure is captured.


## Final implementation verification — 2026-11-09

**Latest verified code/implementation head:** `d6aa703bf0637d65c4a8245ba6cf4d103ae34072`.

**Exact-head Verify:** [#42635842846 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42635842846): 319 Python, 147 Node/browser-engine and 19 Chromium UI tests. IPA-gold schema validation, repository data/evidence audit, external-G2P harness syntax/CLI, locked browser dependency installation, build, generated-data reproducibility and built-page/relative-asset checks all passed.

The LaoNLP audit utility now subtracts malformed-width rows from the usable-record count; the regression test covers that case. The first CI attempt failed only because the new test fixture encoded literal backslash-n characters instead of actual CSV line breaks. The fixture was corrected and the next exact-head run passed.

The `lo-pron` source record now pins the direct module dependencies and first-level data modules as of the Kaikki dump cutoff. It explicitly leaves the transitive dependency closure unpinned; no fully reproducible Lua execution environment is claimed. The 100-page sample's Lao sections all invoke `lo-pron`, but the whole Kaikki extraction remains non-gold and its per-sound provenance remains unresolved.

The MekongPhon v5 comparison remains diagnostic rather than independent accuracy because the 100-word held-out lexicon also contributed to validation-sentence generation and checkpoint selection; the published 13,442-sentence test split is not available in the pinned repository snapshot.

The only open PR is #145, the neural-first architecture proposal; it remains unmerged. The default production route stays hybrid-deterministic. Research readiness is engineering-only: independent expert-adjudicated IPA gold is 0, contextual lexical boundary gold is absent, full Lua transitive dependency provenance remains incomplete, and manual accessibility QA remains PARTIAL.


## Exact-main documentation and coverage correction — 2026-11-09

**Inspected main HEAD:** `1df6fbf362f051de7433913c7c718662bbf193d8` (parent `d6aa703bf0637d65c4a8245ba6cf4d103ae34072`). Work for this continuation stayed on `main`; no branch or PR was modified. The exact-head Verify run [#42636160154 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42636160154) passed all configured gates: IPA-gold structure validation, repository evidence audit, Python tests (319), Node/browser-engine tests (147), external-G2P harness syntax/CLI, locked npm install, generated browser-data regeneration/reproducibility, Chromium UI tests (19), and built-page/relative-asset checks.

### Coverage correction — mandatory interpretation

Earlier documentation sometimes presented 100% coverage without a sufficiently prominent denominator. The valid, narrow claim is **100% visible Ukrainian-side rendering on the named stress sets**, including provisional IPA hints, explicit unknown markers and passthrough. It is not 100% supported IPA or accuracy.

The latest confidence-gated HVULao run reports:
- 1,000/1,000 sentences rendered and 21,534/21,534 analyzed units visibly rendered;
- 346/1,000 IPA-complete sentences (34.6%);
- 94.21% syllable-level typed IPA coverage;
- MekongPhon Neural: 934/1,000 IPA-complete sentences (93.4%) on the same text stress set (not an accuracy result because no IPA gold exists).

The 100-word dictionary-seeded comparison reports ClippyFirst hybrid 85/100 exact, 14.45% segmental CER at 91% typed IPA coverage, and 34.06% tonal CER at 86% coverage. Lao2IPA reports 8.97% / 11.97% CER at 100% coverage; MekongPhon Neural reports 6.64% / 8.29% at 100%. This is materially worse ClippyFirst concordance, not a success to conceal. The reference split is not independent gold and its held-out vocabulary also informed validation-sentence generation/checkpoint selection. Do not call these values expert phonetic accuracy.

The earlier HVULao 66.9% / 67.6% sentence-IPA figures counted provisional preview material as accepted IPA and are superseded by the confidence-gated 34.6% result. The 97.85% syllable figure is likewise superseded by 94.21% in the latest hybrid confidence-gated report. The visible rendering result did not fall; the accepted IPA denominator was corrected.

### Documentation structure and upstream methods

- Root README is the user-facing overview and now reports current confidence-gated results and the distinction between rendering, IPA coverage and accuracy.
- `docs/README.md` adds task-oriented routes for new readers, code contributors, result interpretation, benchmarking and current status; duplicate navigation was removed.
- `docs/audits/README.md` identifies the continuation audit as the canonical current-state record and marks older sections as historical snapshots.
- The leading addendum in `docs/audits/current/REPOSITORY-AND-DOCUMENTATION-CONTINUATION-2026-11-09.md` supersedes stale SHA/CI/metric summaries and records the exact task ledger.
- Unlazy, UI UX Pro Max, Superpowers, Matt Pocock Skills and Ponytail were inspected as workflow/design references only. Their applicable patterns were adapted into documentation and review practice; no external code, skills, hooks, CLI, assets, datasets or runtime dependencies were imported.

### Task ledger

| Task | Status | Evidence / acceptance |
|---|---|---|
| Exact-main engineering verification | DONE_VERIFIED | Verify #42636160154 SUCCESS on `1df6fbf...`; all configured steps succeeded. |
| Correct public coverage and benchmark claims | DONE_VERIFIED after exact-head CI | README and current audit explicitly state 34.6% sentence IPA completeness, 94.21% syllable IPA, 100% visible rendering, and weak 100-word concordance. |
| Documentation navigation and authority | DONE_VERIFIED after exact-head CI | Single index, single master ledger, current-vs-historical audit distinction. |
| Independent IPA gold | BLOCKED | 0 adjudicated records; requires qualified independent annotators, rights-cleared source material and adjudication. |
| Lexical boundaries | PARTIAL | Soft word-list hints are not contextual lexical-boundary gold. |
| Whole-Kaikki IPA provenance | PARTIAL | 100-page sample verified; per-value whole-corpus provenance and full transitive Lua dependency closure absent. |
| Acoustic/prosodic accuracy | BLOCKED | Requires audio and expert phonetic evaluation. |
| Manual accessibility | PARTIAL | Automated tests pass; manual screen-reader/device/zoom/contrast checks remain. |
| PR #145 neural-first | DEFERRED | Conflicts with adopted hybrid-deterministic architecture; requires a separate owner decision. |

**Current readiness:** engineering-verified research prototype; not linguistically release-ready. No linguistic result was promoted to DONE_VERIFIED solely because CI passed.


## Final documentation-head verification — 2026-11-09

The final navigation correction and restoration of the practical-transcription guide in the product index are committed on `main` at `651d83079f9e141a961530d92613a479c53cfa16`. Exact-head Verify [#42641288101 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42641288101) passed: 319 Python tests, 147 Node/browser-engine tests, 19 Chromium UI tests, IPA-gold structure validation, repository evidence audit, external-G2P harness syntax/CLI, locked npm dependencies, generated browser-data reproducibility, and built-page/relative-asset checks. This confirms the documentation changes did not break engineering gates; it does not validate pronunciation.

The final state remains on `main`; no other branch was created for this continuation, no PR was merged/closed, and no existing branch was deleted or rewritten. PR #145 remains open and unmerged. Latest status and corrected coverage are in the leading addendum of `docs/audits/current/REPOSITORY-AND-DOCUMENTATION-CONTINUATION-2026-11-09.md`.


## Verified documentation closeout checkpoint — 2026-11-09

Latest fully verified repository checkpoint before this handoff synchronization: `28556d4cab596b4dc96085d3d709a9bef44f20e2`. Exact-head Verify [#42641467759 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42641467759) passed on that SHA: 319 Python, 147 Node/browser-engine and 19 Chromium UI tests, plus all configured corpus, repository evidence, external harness, locked-install, generated-data and built-site gates. The leading addendum in `docs/audits/current/REPOSITORY-AND-DOCUMENTATION-CONTINUATION-2026-11-09.md` is the latest audit authority. This final synchronization changes documentation only; no production engine, phonological registry, benchmark result or external PR was changed.

## Coverage and competitive-quality objective — 2026-11-09

The product objective is not merely to avoid unsupported IPA. ClippyFirst must pursue (1) 100% practical output coverage on supported real-world input domains, with explicit uncertainty where needed, and (2) best-in-class measured transcription quality against competing engines on the same independently evaluated inputs. These are separate acceptance dimensions; a visible fallback is not counted as phonetic accuracy.

The immediate engineering step adds schema 1.4 diagnostics to the pinned HVULao 1k stress benchmark:
- count every syllable withheld from accepted IPA, even when other syllables in the same sentence have valid IPA;
- report typed-result status and parser/phonology uncertainty categories separately;
- retain aggregate counts only; do not persist source sentences or per-item IPA;
- preserve the distinction between accepted IPA, provisional placeholders, and passthrough.

This is diagnostic instrumentation, not a coverage or accuracy improvement. The next code changes must be driven by the newly measured dominant failure categories and verified against the existing regression suite and fixed benchmark sets. The competitive target must compare ClippyFirst, Lao2IPA and MekongPhon on identical items and report both full-denominator coverage and shared-covered-subset error. Independent IPA adjudication remains necessary before claiming linguistic accuracy.


## HVULao schema-1.4 diagnostic fix and verification — 2026-11-09

The initial benchmark run found a `KeyError` in the newly added withheld-IPA diagnostic aggregation: two deterministic profile stages lacked their `withheld_statuses` counter. This was a benchmark harness defect, not a phonological runtime failure. The deterministic stage state is now created by one `new_rule_stage()` factory, ensuring every profile receives isolated counters. The output includes typed withheld-result statuses as well as uncertainty categories.

A regression test checks that all required counters exist and remain independent between profile instances. Exact-head Verify [#42649144346 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42649144346) on `60969af2f55d6d83e12bbb0a3d0ec5d37c56119f` passed 323 Python tests, 147 browser-engine tests and 19 Chromium tests, plus all configured repository evidence/schema, external-G2P, locked-install, build, generated-data and built-site gates.

The corrected schema-1.4 HVULao benchmark [#42649110626](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42649110626) was still running at the time of this handoff update. The previous failed run is invalid for comparative conclusions. Until the corrected run finishes with zero runtime errors, retain the prior accepted baseline (hybrid 346/1,000 IPA-complete sentences; 94.21% syllable IPA coverage; 1,000/1,000 visible renderings). No linguistic improvement is claimed from instrumentation alone.



## Preserve source IPA across missing Ukrainian target mappings — 2026-11-09

The successful HVULao schema-1.4 diagnostic run [#42649047666](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42649047666) completed with zero runtime errors and revealed that 607 of 1,005 provisional hybrid units were actually `UKRAINIAN-TARGET-UNMAPPED`. The core had been replacing a supported typed IPA result with an unknown PROVISIONAL result when the Ukrainian adapter lacked a correspondence. That conflated source phonetic confidence with target orthographic availability.

The default hybrid now keeps accepted `PhoneticResult` IPA and provenance intact, marks the Ukrainian target as `?`, and records `EVIDENCE LIMITED` / `UKRAINIAN-TARGET-UNMAPPED`; it does not invent a mapping. The Vientiane compatibility profile still withholds uncertain IPA. Regression coverage checks `ເກີ` → retained `/kəː/` (SUPPORTED) with target-only `?`.

The pinned 100-word MekongPhon comparison [#42650433708 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42650433708) on `74748de4684ddb02ba8b95db442ec3079e3893db` reports:
- ClippyFirst hybrid: 6.64% segmental CER at 97% coverage; 29.23% tonal CER at 91% coverage.
- MekongPhon Neural: 6.64% segmental CER and 8.29% tonal CER, both at 100% coverage.
- Lao2IPA: 8.97% segmental CER and 11.97% tonal CER, both at 100% coverage.

Thus ClippyFirst ties MekongPhon on segmental CER on this split, but lags both competitors on coverage and tonal CER. This is dictionary-seeded concordance, not independently adjudicated accuracy; the vocabulary also informed validation-sentence generation/checkpoint selection. Tone-category error on covered categories is 3.81% with 83.33% category coverage, but tonal IPA CER remains the stricter result.

A source/target boundary correction is now included in the mainline. The HVULao schema-1.5 run [#42650543096](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42650543096) is in progress and separately reports target-mapping gaps from IPA-withheld statuses. Until it completes with zero runtime errors and passes the 100% rendering gate, retain the prior accepted HVULao metrics only as the pre-correction baseline; do not claim updated 1k coverage yet.

Exact-head Verify [#42650543260 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42650543260) on `444ef7c832150ba92119245b05ae9b8f61c795f9` passed 324 Python tests, 147 browser-engine tests and 19 Chromium tests, plus all configured evidence/schema, external-G2P, locked-install, build, generated-data and built-site gates. README and current audit have been refreshed; this handoff update and subsequent documentation commits require their own exact-head verification.

**Current status:** rendering target remains 100% on the named stress set; best-in-class segmental concordance is tied on one non-gold split, but tonal quality and coverage do not lead. Independent adjudicated IPA gold remains 0. Readiness remains engineering-verified research prototype, not linguistically release-ready.



## Owner acceptance: no output withholding for low confidence — 2026-11-09

97% segmental / 91% tonal were confidence-gated complete-IPA rates, not acceptable output-coverage rates. The product contract is now explicit: lower confidence must not block output. Every parsed unit emits a supported/uncertain IPA result, a PROVISIONAL grapheme-derived hint, or an explicit ? marker. Tone is emitted as a contour when available; otherwise the result contains a visible ? marker. Unknown markers are not phonetic guesses and remain separately counted.

Implementation:
- The default hybrid core always supplies a Ukrainian-side marker when the typed target adapter cannot map a complete result. It preserves the original source IPA and confidence status.
- Benchmark schema 6.0 now composes segmental output from accepted IPA, provisional segments and unknown markers, and composes tonal output from contours or explicit unknown markers. The 100-word CER includes these markers in the full-set denominator.
- The benchmark artifact reports 100/100 input output coverage and 169/169 syllable units. Accepted segmental IPA confidence remains 97/100 inputs; accepted tone-contour confidence remains 91/100 inputs. These confidence rates are not output blockers.

Schema 6.0 comparison [#42654328706 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42654328706):
- ClippyFirst: 6.15% segmental CER, 90/100 exact, 100% output coverage; 22.90% native-contour tonal CER or 11.39% Mekong-convention evaluation CER, 100% output coverage.
- MekongPhon Neural: 6.64% segmental CER and 8.29% tonal CER, both at 100% output coverage.
- Lao2IPA: 8.97% segmental CER and 11.97% tonal CER, both at 100% output coverage.
- ClippyFirst leads on segmental CER on this reference split, but MekongPhon Neural remains best on tonal CER. The comparison is dictionary-seeded and not independent expert gold.

Exact-head Verify [#42654358111 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42654358111): 327 Python, 147 Node and 19 Chromium tests passed, plus configured build/data/evidence/site gates. README, benchmark report, audit and this handoff have been refreshed; documentation commits after the code verification require a new exact-head run.

The post-fallback HVULao 1k run [#42653641804](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42653641804) remains in progress. The prior accepted schema-1.5 HVULao run verified 1,000/1,000 hybrid renderings and all 21,534 analyzed units. Do not claim the new run's final result until it completes.

**Acceptance ledger:**
- Visible output coverage on 100-word set: DONE_VERIFIED (100/100 inputs, 169/169 units).
- Provisional IPA and explicit unknown tone markers: DONE_VERIFIED; low confidence remains marked.
- Accepted IPA/tone confidence rates: PARTIAL (97% segmental, 91% tonal); these are quality indicators, not rendering gates.
- Independent adjudicated IPA gold: BLOCKED (0 project-adjudicated records); requires qualified Lao phonetics review.



### HVULao schema 1.5 final result — 2026-11-09

The pending post-fallback 1k run completed successfully: [#42653641804 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42653641804), artifact [#13691297821](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42653641804/artifacts/13691297821). It processed 1,000/1,000 rows with zero runtime errors. Hybrid rendering is 1,000/1,000 inputs and 21,534/21,534 analyzed units (100%). The source-side distribution is 16,936 SUPPORTED IPA, 19 UNCERTAIN IPA and 398 PROVISIONAL units; 607 Ukrainian target mappings are unavailable and are marked with target-side ? rather than suppressed. Accepted IPA completeness is 661/1,000 sentences (66.1%) and 97.71% syllable IPA coverage. Neural completes 934/1,000 IPA sentences (93.4%) but rejects 66 inputs under its source limits. HVULao contains no IPA reference, so no accuracy claim follows.

**Current completion state:** the output-coverage target is DONE_VERIFIED on both the 100-word comparison (100/100 inputs, 169/169 units) and the HVULao 1k set (1,000/1,000 inputs, 21,534/21,534 units). Confidence remains visible separately; no unknown marker is promoted to accepted IPA or tone. Independent adjudicated IPA gold remains BLOCKED at 0 project-adjudicated records.


## External Lao engine suite — 2026-11-09 continuation

The pinned MekongPhon 100-word comparison has now been rerun across ClippyFirst, MekongPhon Neural, Lao2IPA, Epitran, orthography2ipa, Transphone and LanguageNet Phonetisaurus. All seven produced 100/100 output rows. Empty/failed external predictions now render as explicit `?`, are included in full-set CER, and are tracked separately from engine-success coverage. Unexpected runtime exceptions still fail CI.

- External suite: [#42662067748 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42662067748); aggregate artifact [#13695780763](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42662067748/artifacts/13695780763).
- Phonetisaurus aggregate: [#13694282552](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42662067748/artifacts/13694282552).
- Exact-head code/test Verify: [#42662095956 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42662095956).
- ClippyFirst segmental CER 6.15% (90/100 exact) leads this split; MekongPhon Neural tonal CER 8.29% (74/100 exact) remains best. ClippyFirst native tonal CER is 22.90%, or 11.39% under the evaluation-only Mekong contour convention.
- Output coverage is not accuracy. Independent expert-adjudicated IPA gold remains absent. FLORES+, HPLT, FLEURS and Common Voice remain separate TODO coverage/stress expansions pending pinned extraction and license/provenance checks.
- Current exact main head at this documentation update: `0c2c057fe571582e2c33f95618b56ae7e105d7db`; exact-head Verify is running.


## Hybrid v2 — 2026-11-09

Implemented an opt-in second hybrid in `src/lao_ukrainian/hybrid_v2.py` and CLI `--engine hybrid-v2`. It takes segmental IPA and Ukrainian output only from the deterministic ClippyFirst hybrid, and overlays MekongPhon tonal contours only after a clean typed-IPA parse and unique ordered tone-contour decomposition matching the deterministic syllable count. It maps the five registered MekongPhon contours to tone categories, records raw neural IPA/model revision/provenance and any disagreement, and withholds unknown, unsupported, unresolved-minor or misaligned tones. Neural inference failures are not silently replaced by deterministic output. Tests added; exact-head CI and a same-split benchmark are required before default promotion. Browser integration is deferred until a supported inference backend exists.


### Hybrid v2 alignment correction

The first v2 benchmark revealed that the neural decoder omits explicit syllable delimiters on many multi-syllable outputs. The strict parser-boundary gate withheld 51/100 words and regressed tonal CER to 19.91% (46/100 exact). The aligner was changed to parse the ordered tone-symbol stream into a unique sequence of registered contours with length exactly equal to the deterministic syllable count. This supports multi-syllable output without guessing boundaries; ambiguous contour decompositions are still withheld. The corrected same-split benchmark and exact-head Verify are pending.


## Hybrid v2 dual-lane contract — 2026-11-09

Do not synthesize one IPA string by appending neural tone contours to deterministic segmental phones: the same-split trial regressed tonal CER to 14.96% (62/100 exact), worse than the original deterministic hybrid's 11.39% (69/100 exact). The current v2 implementation keeps the best measured fields separate: ClippyFirst segmental IPA and Ukrainian output, untouched MekongPhon tonal IPA, plus optional UNCERTAIN per-syllable tone metadata when a unique ordered contour decomposition matches the deterministic syllable count. This is a two-lane result, not a fused IPA string. Same-split score and exact-head CI determine promotion.


### Hybrid v2 availability behavior

Expected optional-neural dependency, runtime, model I/O and input-length errors preserve the deterministic Ukrainian lane with explicit `NEURAL_UNAVAILABLE` status and warning. Invalid input remains rejected. Unexpected programming exceptions propagate. This is a visible fallback, not a claimed neural tone result.


### Hybrid v2 same-split results — 2026-11-09

The dual-lane v2 benchmark completed successfully on the pinned MekongPhon 100-word split: [Verify #42673479442 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42673479442) and [benchmark #42673479457 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42673479457), aggregate artifact [#13698843728](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42673479457/artifacts/13698843728). Benchmark code commit: `dd425ae5458ed1ed840fd7eaa13c373e80073cfa`.

| Hybrid v2 lane | CER | Exact | Coverage |
|---|---:|---:|---:|
| Segmental IPA — ClippyFirst hybrid | **6.15%** | **90/100** | 100/100 |
| Tonal IPA — untouched MekongPhon Neural output | **8.29%** | **74/100** | 100/100 |
| Ukrainian rendering — deterministic IPA adapter | n/a | n/a | **100/100 inputs; 169/169 units** |

The previous deterministic hybrid's Mekong-convention tonal CER was 11.39% (69/100 exact), so v2 improves the selected tonal lane while preserving the best segmental lane. The model's full tonal IPA remains separate; no artificial segmental+tone string is synthesized. Ordered tone contours could be associated with 112/169 syllable units (66.27%); those per-syllable predictions remain UNCERTAIN. Accepted project-adjudicated tonal confidence is 0 because the project has no independent tone gold. Runtime errors: 0. The dictionary-seeded 100-word benchmark is not independent expert gold and must not be described as whole-language accuracy.

**Task ledger:** same-split dual-lane comparison DONE_VERIFIED; explicit neural-unavailable fallback regression test DONE_VERIFIED; 1k sentence-domain v2 stress benchmark TODO (existing HVULao 1k results apply to the prior deterministic hybrid and neural comparator, not v2); browser integration DEFERRED pending a separately deployed inference backend. Hybrid v2 remains opt-in and does not replace the browser/default engine.


## Hybrid v2 — independent HVULao 1k sentence-domain stress result (2026-11-09)

Exact-head run: [Hybrid v2 HVULao 1k #42676571999 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42676571999), on code head `89311c56b89dfbaaecc40bac9eaa500304a26647`. Aggregate-only artifact [#13701372050](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42676571999/artifacts/13701372050), SHA-256 `2adad0071919f499900c37c36bf3c80f827db1c89bc0eae012cf086a29400991`.

| Hybrid v2 measure | Result |
|---|---:|
| Ukrainian rendering | **1,000/1,000 rows (100%)** |
| Rendered source units | **21,534/21,534 (100%)** |
| Complete segmental IPA sentences | 661/1,000 (66.1%) |
| Segmental IPA units | 16,955/17,353 (97.706%) |
| SUPPORTED segmental units | 16,936 |
| UNCERTAIN segmental units | 19 |
| Raw neural tonal IPA outputs | 934/1,000 (93.4%) |
| Parseable tonal IPA outputs | 228/1,000 (22.8%) |
| Rows with fully order-aligned tone associations | 10/1,000 (1.0%) |
| Rows with partial tone associations | 4/1,000 (0.4%) |
| Neural tone predictions | 200/17,353 phonetic units (1.153%) |
| Unexpected runtime errors | **0** |

Tone alignment status counts: NOT_ALIGNED 920, ORDER_ALIGNED 10, PARTIAL 4. The neural model explicitly rejected 66 inputs (61 source-codepoint-limit; 5 unsupported-character). Tone predictions remain UNCERTAIN; no tone category is promoted to adjudicated truth.

**Interpretation:** Hybrid v2 preserves 100% Ukrainian-side rendering on this corpus, but this is not 100% accepted IPA or 100% pronunciation coverage. Complete sentence IPA is 66.1%; syllable-level segmental IPA coverage is 97.706%. Parseable full tonal IPA is only 22.8%, and per-syllable tone association is sparse (200 units). The HVULao split contains no IPA gold, so these are engineering coverage/parseability metrics, not phonetic accuracy. The 100% rendering count includes typed PROVISIONAL units and explicit unknown target markers; it must never be represented as 100% verified phonetic transcription.

**Task ledger:** Hybrid v2 1k sentence-domain run DONE_VERIFIED (stress/coverage only); 100% Ukrainian rendering DONE_VERIFIED; complete segmental IPA PARTIAL; parseable tonal IPA PARTIAL; per-syllable tone association PARTIAL; independent IPA accuracy BLOCKED (requires independently adjudicated IPA gold); neural input acceptance TODO/evidence-limited (define safe policy for 66 explicit rejections; never truncate or strip silently). Browser integration remains DEFERRED until a supported inference backend is available.

The dedicated workflow `hybrid-v2-hvulao-1k.yml` and script `benchmark_hybrid_v2_hvulao_1k.py` already implement this test. Do not duplicate it inside the older three-engine benchmark workflow.


## GitHub Pages Hybrid v2 browser port — 2026-11-09

- Reviewed starting `main`: `673e36fddcbed7f073a448bf54cd1edf44a6b10f`.
- Work branch: `feat/pages-hybrid-v2-browser`.
- The currently deployed Pages runtime is still the JavaScript `hybrid-deterministic` engine; it does not load the Python Hybrid v2 neural tonal model.
- Added a browser-side Hybrid v2 external-IPA parser / conservative tone combiner in `web/hybrid-v2.js`, tests in `web/hybrid-v2.test.js`, and wired the tests into `npm test`. This is only the result-combination boundary: no ONNX checkpoint, tokenizer or browser neural inference is included yet. Status: **PARTIAL** pending CI and Python/browser parity.
- Latest source benchmark: [Hybrid v2 HVULao 1k run #42680434577](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42680434577), artifact [13701914558](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42680434577/artifacts/13701914558): 1,000/1,000 deterministic rendering rows; 934 raw neural outputs; only 228 parseable tonal IPA rows; 706 parser rejections for unsupported IPA symbols; 10 order-aligned and 4 partial tone-association rows; zero runtime errors. HVULao has no IPA gold, so this is not accuracy.
- Upstream checkpoint: `byumatrixlab/lao-ipa-tonal`, revision `e02608cfcb18abfe6b1916f5f4774bfac9ac788d`, Apache-2.0, 33.6M parameters, BERT encoder–decoder, 128-token limit. A browser port needs a proven custom ONNX export / runtime; do not assume Transformers.js supports this exact architecture out of the box.
- Canonical continuation and acceptance criteria: [GitHub Pages Hybrid v2 browser-port record](research/GITHUB-PAGES-HYBRID-V2-BROWSER-PORT-2026-11-09.md).
- **Remaining:** exact checkpoint + tokenizer ONNX export; Python/browser decoded-output parity; local browser tokenizer and autoregressive decoder; quantized static model assets inside Pages; full UI integration; CPU/WASM and optional WebGPU tests; cold/warm latency, memory, local-only network audit, Pages size and deployment verification.
- **Do not claim deployment:** this branch has not been merged or deployed. Existing main Pages remains deterministic-only. Full neural Hybrid v2 is not release-ready.


---

## GitHub Pages browser-local Hybrid v2 — 2026-11-09

A dedicated continuation branch and PR #158 implement the latest Python Hybrid v2 neural tonal channel as a browser-native JavaScript/WASM runtime. This does not replace the existing deterministic default engine or make neural tone authoritative.

- Branch: `feat/pages-hybrid-v2-browser`, based on reviewed main checkpoint `673e36fddcbed7f073a448bf54cd1edf44a6b10f`.
- PR: [#158 — Add browser Hybrid v2 tone-alignment boundary](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/158). Open; do not merge until full exact-head preview passes.
- Model: `byumatrixlab/lao-ipa-tonal`, immutable revision `e02608cfcb18abfe6b1916f5f4774bfac9ac788d`; upstream model card Apache-2.0. No external inference service.
- ONNX export: [workflow #42696469630 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42696469630), artifact [13709122743](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42696469630/artifacts/13709122743). Pinned FP32 encoder/decoder and dynamic per-channel INT8 graphs; Python greedy parity; tokenizer files and checksums.
- Browser runtime parity: Transformers.js 4.3.2 + ONNX Runtime Web 1.31.1 WASM; three fixed fixtures prove encoder tensor parity and beam-five decoded token/IPA parity for FP32 and INT8. This validates implementation parity only, not phonetic accuracy.
- Implemented: browser Hybrid v2 IPA/tone adapter, lazy local inference, 5-beam decoder, separate UI panel, WASM bundling, minimal INT8 model packaging guarded by browser parity evidence, non-deploying Pages preview workflow.
- First Chromium integration test exposed a Transformers.js local tokenizer path issue (`tokenizer_class` undefined). Corrected in commit `54063e92b52a476185c09a69947f54fb14afe756` by using local tokenizer subdirectory IDs resolved against `env.localModelPath`.
- Exact-head full preview after that correction: [#42696777234](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42696777234). At this entry's writing it was still in progress; UI and Pages packaging remain PARTIAL until its terminal result is checked.
- Latest verify [#42696788826 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42696788826) on runtime-fix commit `54063e9...`: repository data/evidence audit, Python tests, Node tests, generated-data reproducibility, 19 Chromium UI tests and built-page checks passed. This Verify job excludes the model-specific preview test.
- No production deployment is claimed. Merge to main only after model-specific Chromium inference, artifact size/assets, and deployment workflow all pass. Then verify Pages deployment and live same-origin model/WASM assets.
- The existing main default remains `hybrid-deterministic`; deterministic Ukrainian output is unchanged; all neural tone predictions remain `UNCERTAIN`. WebGPU acceleration is deferred; WASM is the portable baseline.

| Browser Hybrid v2 task | Status | Remaining acceptance |
|---|---|---|
| Pinned ONNX export + Python parity | DONE_VERIFIED | Workflow #42696469630 |
| Transformers.js tokenizers + WASM beam-five parity | DONE_VERIFIED | Three pinned fixtures; FP32/INT8 |
| Browser tone parser/adapter | DONE_VERIFIED | Existing adapter tests and provenance contract |
| Local runtime and separate UI | PARTIAL | Model-specific Chromium test after tokenizer-path fix |
| Pages static model/runtime packaging | PARTIAL | Latest preview artifact/size/live deploy |
| Production Pages deployment | TODO | Merge only after all preview gates; successful deployment + live smoke test |
| Independent phonetic accuracy | BLOCKED | No adjudicated IPA gold; implementation parity is not linguistic accuracy |

The detailed evidence and correction history is in `docs/research/GITHUB-PAGES-HYBRID-V2-BROWSER-PORT-2026-11-09.md`.


### Browser Hybrid v2 — verified local runtime update (2026-11-09, 21:07 UTC)

- Successful full Pages preview: [#42699110323](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42699110323), head `e74602ef10ed55a0d6225d4914669c8de979d9f8`. Python ONNX export, FP32/INT8 tokenizer and beam-five parity, model preparation with Apache license/NOTICE, Chromium inference, artifact checks and upload all passed.
- Chromium measured `ຂາ` at 1,272 ms cold / 177 ms warm on the CI local server; output `kʰaː˩˧`, `ORDER_ALIGNED`, parser `SUPPORTED`, zero external network requests. These are CI/local timings, not general device or internet guarantees.
- Static preview artifact [13709754651](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42698861280/artifacts/13709754651): 40,377,012 bytes compressed, 56,452,048 bytes unpacked. Only the default WASM loader and binary are shipped; model weights are 39.8 MB total INT8. Apache LICENSE and attribution NOTICE are included.
- Native Node ONNX install scripts are skipped in browser-only workflows; this removes an unused NuGet download path that previously caused intermittent ETIMEDOUT. Verify succeeded after this change.
- Browser test now also verifies that multi-syllable `ສະບາຍດີ` retains raw IPA while `NOT_ALIGNED` and emits no guessed tone associations. Current PR #158 head: `057fa8b5c819a022b24469e494684ec34436dbbc`. Exact-head preview #42699464033 and Verify #42699475181 were still running at note time; check terminal status.
- Pages workflow has live smoke checks for UI, manifest, both model weights, both tokenizer JSONs, WASM loader/binary, NOTICE and LICENSE. **No production deployment yet.** Merge PR #158 only after latest exact-head checks pass; then verify the main Pages deployment and live assets.



### Final browser-runtime package gate — 2026-11-09, 21:15 UTC

- Latest exact-head preview [#42700501740](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42700501740) SUCCESS and latest exact-head Verify [#42700510670](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42700510670) SUCCESS on `32a8f27ac2f9229f61a98611828d8d39e12f3d52`.
- Chromium explicitly tested `crossOriginIsolated === false`; WASM inference still passes with `numThreads=1`. GitHub Pages does not require COOP/COEP headers.
- Bundle license scanner now derives npm packages from esbuild metafile inputs and copies license texts. The preview includes notices for Transformers.js 4.3.2 (Apache-2.0), ONNX Runtime common 1.30.0 (MIT), ONNX Runtime Web 1.31.1 (MIT), plus model Apache-2.0 LICENSE/NOTICE.
- Final preview artifact [13711776359](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42700501740/artifacts/13711776359): 40.38 MB ZIP / 56.47 MB unpacked, 34 files.
- Browser test verifies aligned `ຂາ` and unaligned multi-syllable `ສະບາຍດີ`, no invented tone associations, zero external requests. Prior measured local-server cold/warm times: 1.27 s / 177 ms (later run 1.115 s / 198 ms).
Deployment is verified and live; see the final 2026-11-10 status entry below.





### 2026-11-10 — final GitHub Pages deployment state

**DEPLOYED and live:** [Lao–Ukrainian Phonetic System](https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/). The latest main commit at this handoff update is `5bb6d16a95158f6918b8ceab8735869709d4c4d9`; PR [#158](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/158) merged at `7fb44acdac0eeb670ef883c0296eb6e16ae420e5`.

- Main Verify [#42776069925](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42776069925): SUCCESS on final main SHA `5bb6d16...`.
- Pages deployment [#42776069784](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42776069784): SUCCESS, including live smoke-test. It fetched both HTML pages, app/data/CSS, Hybrid v2 JS bundle, WASM loader and binary, runtime third-party notices, model manifest, Apache LICENSE/NOTICE, both tokenizer JSON files, and INT8 ONNX encoder/decoder from `https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/`. Manifest model ID and immutable revision were checked; all requests succeeded.
- Pages artifact [13743688308](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42776069784/artifacts/13743688308): 40,375,107 bytes.
- Browser Chromium run: 20 passed. Latest measured local inference: 1,601 ms cold / 237 ms warm; `externalRequests=[]`. The browser uses ONNX Runtime Web WASM, beam size 5, no API/backend/CDN. The short aligned and multi-syllable ambiguous alignment cases remain separately represented.
- Cache-busting query strings for `web/app.js` and `web/styles.css` are present in `index.html`.
- `actions/deploy-pages@v5` caps its timeout at 600,000 ms. An attempted 1,800,000 ms value was clamped by the action and emitted a warning; the workflow is corrected to the supported 600,000 ms maximum in `5bb6d16...`. The corrected deployment run succeeded without the clamp warning.

**Readiness:** the browser-local Hybrid v2 implementation is deployed and operational as a technical prototype. It is **not yet a phonetic-accuracy-validated release**: the independent adjudicated IPA gold corpus is still empty, multi-syllable tone alignment can be `NOT_ALIGNED`, and all neural tone predictions remain `UNCERTAIN`. Deterministic Ukrainian output remains authoritative. The next genuine acceptance gate is expert IPA annotation/adjudication and an independently measured accuracy benchmark, not more deployment work.


---

## Long-form fallback and IPA visibility correction — 2026-11-10

**Starting main:** `0834f2f4fd3caaa6dc2924ef3dafb93ed29eee41` (the preceding Pages republish trigger). **Implementation was applied directly to `main`**, as explicitly requested; it consists of focused sequential commits. The final code/test commit at the time of this handoff update is `7ea3de1826c164f517f325f36d916d0d9fe31aef`; subsequent documentation commits are recorded by their resulting SHA in GitHub.

### Reproduced root causes

- The main IPA summary in `web/app.js` displayed only `syllable.ipa`; when that field was absent it rendered `?`, even when the typed grapheme preview already held provisional IPA in `syllable.graphemePreview.ipaPreview`.
- The fallback assembled one unknown marker per unresolved grapheme. Long unresolved runs therefore became long repeated question-mark tails.

### Changes

- The IPA summary now prefers supported/uncertain `syllable.ipa`, then displays the available provisional grapheme IPA hint, and falls back to `?` only when neither exists. The provisional uncertainty is retained as a marker.
- Python and browser typed fallback builders cap unresolved positions within one fallback unit at three `?` markers; a single unresolved unit remains one `?`. This is an uncertainty indicator, not a one-to-one grapheme encoding.
- Added regressions for the supplied `ພຣະຣາຊອານາຈັກຣ໌ລາວ` input across Python, browser engine and actual site UI. Assertions intentionally cover availability of provisional IPA and bounded uncertainty, not a fabricated gold transcription.
- Updated the canonical fallback guide in place.

### Task ledger

| Work item | Status | Evidence / acceptance |
|---|---|---|
| Expose provisional IPA in the main IPA summary | DONE_VERIFIED | `web/app.js`; exact-head Chromium assertion in Verify #42830796088 |
| Bound unresolved marker runs | DONE_VERIFIED | Python `from_provisional_preview()` and browser hybrid fallback cap at three markers; 338 Python + 156 Node tests passed |
| Long Lao phrase regression | DONE_VERIFIED | `tests/test_grapheme_preview.py`, `web/engine.test.js`, `tests/browser/site.spec.js`; all passed in Verify #42830796088 |
| Canonical fallback documentation | DONE_VERIFIED as a documentation edit | `docs/lao-grapheme-ipa-preview.md` explains the display priority, confidence markers and test boundary |
| Independent IPA for the supplied phrase | BLOCKED / evidence-limited | No source-located, rights-cleared, independently adjudicated expert IPA for this exact phrase; tests must not invent it |

### Verification state at handoff update

- Earlier verification attempts on intermediate commits failed because a newly added test regex was incorrectly escaped. That test-only syntax defect was corrected in later commits; those earlier failures are not counted as successful verification.
- Exact-head Verify and Pages runs for the corrected code must be checked to terminal state before marking implementation `DONE_VERIFIED` or claiming a new deployment. The previously deployed site remains the last known successful production artifact until the new Pages workflow succeeds.
- Required acceptance: full Python suite, full Node suite, Chromium UI regression, build, generated-data drift check, and Pages artifact/deployment smoke tests. Do not infer linguistic correctness from these engineering checks.


### Exact-head engineering verification — 2026-11-10

- Final implementation/cache-bust head: `85c0581726c4de659bfe002b61b2bdfdaecfe024` on `main`.
- Exact-head Verify [#42830796088 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42830796088).
- Results: 338 Python tests passed; 156 Node tests passed; 20 Chromium UI tests passed. The exact supplied long Lao phrase regression passed, including provisional IPA visibility in the main IPA field, explicit low-confidence disclosure, and no question-mark run longer than three.
- Repository data/evidence audit, independent IPA gold structure validation, external-G2P syntax/CLI validation, build, generated browser-data reproducibility, built-page/relative-asset checks all passed.
- Pages workflow [#42830796208 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42830796208) deployed application SHA `85c0581726c4de659bfe002b61b2bdfdaecfe024`; artifact upload, deployment and live same-origin smoke checks all passed.


### Final publication and handoff — 2026-11-10

- **Deployed site:** [https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/](https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/)
- **Application commit deployed:** `85c0581726c4de659bfe002b61b2bdfdaecfe024`.
- **Pages workflow:** [#42830796208 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42830796208). Artifact `13771951564`, 40,375,698 bytes. Build, browser regression, actual built-site Hybrid v2 interaction, artifact validation/upload, deployment and live smoke-test all passed.
- **Exact application verification:** [#42830796088 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42830796088): 338 Python, 156 Node and 20 Chromium tests passed; repository data/evidence audit, IPA-gold schema validation, generated-data reproducibility and built-page checks passed.
- **Latest documentation-only main update before this final handoff edit:** `e4a6018fcc5fd862c98aa41b2eab9d5a1560ff04`. README, canonical fallback guide, changelog, current audit and this master handoff now agree. The final handoff edit itself is committed immediately after this base; its resulting SHA is reported in the execution summary.

**Outcome:** the user's reported UI defect is fixed and deployed. The main IPA field shows available provisional IPA hints; uncertainty remains explicitly low-confidence; unresolved marker runs are bounded to three. The supplied long phrase is an engineering regression target only. Its exact expert IPA remains **BLOCKED / evidence-limited** because the bundled orthographic lexical hints do not contain the phrase and are not pronunciation sources. The independent adjudicated Lao IPA gold corpus remains 0. Do not call this linguistically validated or claim an expert-confirmed reading.

## Public web service simplification — 2026-11-10

**User decision:** remove the browser Hybrid v2 neural tonal IPA panel and its first-run model/WASM download from the public service. The website remains deterministic IPA → Ukrainian, with the separate romanization mode. Python Hybrid v2/MekongPhon engines, benchmark scripts, evidence and CLI research are retained; no research capability or historical evidence is silently discarded.

### Implementation changes

- Removed the neural result card and all corresponding browser DOM bindings, lazy inference imports, button/copy handlers and panel styles.
- Simplified scripts/build_web.py to copy only the two static pages and browser assets; it no longer bundles Transformers.js, ONNX Runtime Web, WASM binaries or runtime license notices.
- Simplified Pages workflow to npm ci → Node tests → deterministic static build → Chromium UI tests → artifact check → Pages deployment → same-origin smoke test. The artifact explicitly rejects model directories, vendor WASM and neural bundle outputs and is capped at 20 MB.
- Removed browser-only ONNX export/runtime verification/Pages model staging scripts, web neural modules/tests, model-specific browser test, ONNX model export workflow, preview workflow and unused ONNX Runtime license file.
- Added a Chromium regression ensuring the public site exposes no model panel, 40 MB model download note or Hybrid v2 run button while deterministic transcription still works.

### Branch / PR reconciliation

- 28 branches were inventoried and compared with main; 3 open PRs were inspected (#145, #160, #162).
- PR #145 proposes a neural-first default and conflicts with the retained deterministic IPA-first public contract; it is not merged.
- PR #160 contains benchmark workflow/docs reconciliation and is a candidate for integration after exact-head CI and conflict review.
- PR #162 is a Python-only experimental multi-engine comparator based on #160; it is not a browser engine and is not required by the public service. Keep it research-only and integrate only after its exact final head is verified.
- Numerous older branches are divergent snapshots of already merged features or superseded architecture. Their unique commits are to be reconciled by content and evidence, not merged wholesale over current main. Do not delete branch refs; preserve provenance/history.

### Acceptance ledger

| Item | Status | Acceptance |
|---|---|---|
| Remove neural panel and lazy browser inference from HTML/JS/CSS | DONE_VERIFIED (implementation) | Code changes committed; exact-head Chromium regression pending |
| Remove ONNX/WASM/model export from Pages build and workflow | DONE_VERIFIED (implementation) | Static-only build/workflow committed; exact-head Pages workflow pending |
| Preserve Python Hybrid v2/MekongPhon research code | DONE_VERIFIED (scope) | Python model adapters and benchmark assets retained |
| Full regression, build, browser and live Pages smoke | TODO | Exact-head Verify and Pages runs must reach SUCCESS |
| Reconcile open benchmark PRs and branch-only evidence | PARTIAL | #160/#162 pending exact merge-gate decision; #145 architecture conflict |
| Independent expert-adjudicated IPA gold | BLOCKED / evidence-limited | Gold corpus remains 0; requires rights-cleared expert annotation and adjudication |

**Current implementation checkpoint:** after the cleanup batch, verify the exact current main head and update this ledger with real run IDs/results. Do not claim the new website deployment until Pages live smoke-test passes.
## Branch consolidation — 2026-11-10

### Ported and verified research work

- PR #162 branch code was ported selectively to main: `meta_hybrid_v3.py`, its unit tests, CLI option and public API exports. The exact branch head passed Verify [#42822261651 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42822261651) and external benchmark [#42822253479 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42822253479). Meta-Hybrid v3 remains Python/CLI research-only; it never votes and never changes deterministic Ukrainian output.
- PR #160's external benchmark workflow branch-trigger support was ported to main. Its benchmark reconciliation is now documented in the research inventory and README; its old workflow verification edits were not copied over the new static-only Pages/Verify gates.
- The unique Laonetics branch-only benchmark was ported: aggregate-only script, isolated workflow and report. Final run [#42828308429 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42828308429), artifact [13768874616](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42828308429/artifacts/13768874616): 47/100 exact, 13.95% CER, 100/100 output coverage. Upstream declares CC-BY-NC-4.0; no code/weights enter the product and production promotion is DEFERRED.

### Branch disposition

| Branch / PR | Disposition | Reason / evidence |
|---|---|---|
| `benchmark/current-main-comparative-20261110` / #160 | PARTIALLY PORTED; PR ready to close as superseded | External workflow branch triggers and comparative evidence are now in main; do not copy stale verify workflow over static-only gates |
| `benchmark/meta-hybrid-v3-multiengine-r2-20261110` / #162 | CODE PORTED; PR ready to close as superseded | New comparator module, CLI/API and tests integrated; branch exact-head Verify and external benchmark passed; current main Verify pending |
| `benchmark/laonetics-same-set-20261110` | PORTED | Script/workflow/report integrated; final run and artifact cited above; research-only due NC license and weaker result |
| `feat/mekongphon-first-stage` / #145 | BLOCKED / not merged | Would change the deterministic default to neural-first; keep separate until production architecture is explicitly reconsidered |
| 12 branches with merged PRs | ALREADY IN MAIN | Their merge commits and later mainline tests establish integration; retained branch refs are historical provenance |
| 11 closed-unmerged historical branches | SUPERSEDED / evidence review | Old snapshots of features now present in main or research alternatives superseded by later work; no wholesale merge into current code |
| `feature/meta-hybrid-v3-multiengine-20261110` | SUPERSEDED | Older duplicate branch is behind main; r2 branch work is ported |

Branch refs are retained to preserve provenance; no force-push or branch deletion was performed. The user request to consolidate work is handled by porting unique, verified changes and marking superseded/conflicting snapshots, not by merging stale histories blindly.
## Final cleanup verification and publication — 2026-11-10

- Main application cleanup commit deployed: `3b0692b86fdab188e80207a30c76cbcba80aa4e7`.
- Pages [#42839499385 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42839499385): deterministic-only build, 148 Node tests, 21 Chromium tests, artifact checks, upload, deployment and live same-origin smoke all passed. GitHub Pages artifact `13774124879` is 48,002 bytes; previous model deployment artifact was 40,375,698 bytes.
- Exact mainline Verify [#42840912136 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42840912136) on source head `e14aaf264343d99fa39c09ec93c454a7e9d9603d`: 344 Python tests, 148 Node tests and 21 Chromium tests passed; independent IPA-gold schema validation, repository data/evidence audit, optional external-G2P syntax/CLI, static build, generated-data reproducibility and built-page checks passed.
- PR #160 and #162 were closed as superseded after their compatible benchmark workflow, Meta-Hybrid v3 Python module/tests/CLI/API and research documentation were ported to main. PR #145 remains open with an explicit note because it proposes a neural-first CLI default, which conflicts with the current deterministic-default architecture.
- The Laonetics research branch was consolidated into main as an aggregate-only script, isolated workflow and report. Run #42828308429 SUCCESS; 47/100 exact, 13.95% CER, 100/100 coverage. Its CC-BY-NC-4.0 license excludes product promotion.
- All 28 branch refs were inventoried. Already merged branches remain represented in main; unique verified work was ported; superseded snapshots were not merged wholesale. Branch refs were preserved; no force-push or branch deletion.

**Readiness:** public static service cleanup is engineering-verified and deployed. The repository remains a research prototype rather than a linguistically validated release because independent adjudicated Lao IPA gold remains 0; manual assistive-technology/device QA also remains outside these automated checks.

## Research CLI line-break regression — DONE_VERIFIED, 2026-11-10

- **PR:** [#164 — Fix research CLI line breaks](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/164).
- **Starting main:** 2b492771785564247ad26f6d911e7c36204817f0; **implementation/test head:** 6cf650ff892ff8bf82d455cb665d38427eb6c256; **documentation-complete head:** e5af9e5462ec57ec6d858fa25824cd517a7646c6.
- Test-first regression run [#42859192089 — expected RED](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42859192089): both new tests failed because the text CLI printed a literal backslash-n between the input and engine label.
- Implementation-head Verify [#42859285823 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42859285823) and documentation-complete exact-head Verify [#42859601706 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42859601706): **346 Python, 152 Node and 22 Chromium tests passed** on both heads. IPA-gold structure validation, repository data/evidence audit, optional external-G2P syntax/CLI, clean locked npm install, static build, generated-data reproducibility, real Chromium tests and built-page/relative-asset checks passed.
- Corrected the hybrid-v2 and meta-hybrid-v3 human-readable CLI headers to use actual line breaks. Added two observable CLI regression tests. No engine selection/default, IPA mapping, model, browser asset or Pages deployment behavior changed.
- PR #145 remains open and unmerged: it changes the Python CLI default to neural-first, whereas the current system specification explicitly retains deterministic rules as the default and neural models as opt-in research tooling. Its branch is preserved for a separate architecture decision; no unrelated branch work was imported.

**Acceptance:** CLI formatting fix — DONE_VERIFIED. Linguistic readiness is unchanged: independent adjudicated IPA gold remains 0; this engineering fix makes no pronunciation-accuracy claim.


## Standalone MekongPhon IPA stage — DONE_VERIFIED, 2026-11-10

- **PR:** [#165 — Expose MekongPhon stage-one typed IPA API](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/165), based on main 795aa159dce25477491f71d23c03f11fc48801db.
- Adds MekongPhonIPAResult, MekongPhonEngine.transcribe_ipa() and package-level transcribe_ipa(). The stage stops at typed IPA, preserves raw output/provenance/tone metadata and does not call the Ukrainian adapter. Existing transcribe()/transcribe_lao() now explicitly continue through the target adapter. The deterministic default and CLI defaults remain unchanged.
- The benchmark smoke path now calls the stage-one API, so model smoke validation does not conflate G2P with Ukrainian target adaptation. The workflow explicitly includes this feature branch to run pinned model inference.
- Test-first RED: [#42861065170](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42861065170), 348 tests with the two expected missing-API failures.
- API-stage actual model benchmark: [#42861658338 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42861658338), schema 8.0, both pinned MekongPhon models loaded and completed the 100-word held-out comparison; artifact [13785117940](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42861658338/artifacts/13785117940).
- Exact implementation-head Verify [#42861658071 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42861658071): 348 Python, 152 Node and 22 Chromium tests; data/evidence audit, IPA schema, build, generated-data reproducibility and built-site checks passed. A third regression test verifies that the full transcribe() path still performs Ukrainian adaptation. Final documentation-complete branch head d69be801bfd12c71c81e5965bc5bf0845815502d passed exact-head Verify [#42862638316 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42862638316): **349 Python, 152 Node and 22 Chromium tests passed**, plus repository audit, IPA schema validation, build, generated-data reproducibility and built-page/relative-asset checks.
- Current documentation includes the fresh schema-8 100-word rerun, schema-1.5 HVULao 1k stress rerun, and a separate Hybrid v2 1k stress report. None of these stress/lexicon references is independent adjudicated IPA gold.
- PR #145 remains open and unmerged. It is 292 commits behind main and 24 commits ahead, and proposes a neural-first CLI default that conflicts with the current deterministic-default specification. The stage-one API was selectively implemented without importing that default change.

**Acceptance:** API stage separation and full two-stage adaptation path — DONE_VERIFIED. No production website or default engine behavior changes.

## Public MekongPhon IPA API documentation and export contract — DONE_VERIFIED, 2026-11-10

- **PR:** [#167 — Document and test the public MekongPhon IPA API](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/167).
- **Base main:** `20a44ab4c3730434bd0176a699853b796fa8fd1d`; implementation/test head: `1c029b841651b11283f0e19b1f5358078e0bfb4c`.
- README now documents both package-level paths: `transcribe_ipa()` stops at typed source IPA, while `transcribe_lao()` explicitly continues through the Ukrainian target adapter. The codebase map now reflects the current implementation, stage boundary, result types, test locations and mainline verification evidence.
- Added a regression proving that `MekongPhonIPAResult` and `transcribe_ipa` are exported from the package root. This checks the documented public import path without downloading neural weights.
- Exact-head Verify [#42871293571 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42871293571): **350 Python, 152 Node and 22 Chromium tests passed**. IPA-gold schema validation, repository data/evidence audit, external-G2P syntax/CLI, locked npm install, browser tests, static build, generated-data reproducibility and built-page/relative-asset checks all passed.
- No engine default, model configuration, linguistic mapping, neural runtime, browser code or Pages artifact changed. The neural API remains opt-in Python research tooling; the public site remains deterministic.

**Acceptance:** public API documentation and package-export regression — DONE_VERIFIED. Independent adjudicated IPA gold remains 0; no phonetic-accuracy claim is added.

## Public MekongPhon API, codebase map and benchmark-summary refresh — DONE_VERIFIED, 2026-11-10

- **PR:** [#167 — Document typed MekongPhon API and refresh benchmark summary](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/167), squash-merged to `main` as `d5b21b1476f6eb7bb0db8174f93ed027ab5fd944`.
- **Base main:** `20a44ab4c3730434bd0176a699853b796fa8fd1d`; **documentation-complete PR head:** `f09b39a215f3ee04b766677e0b74f5de5c2803b2`.
- README now demonstrates package-level `transcribe_ipa()` (stage 1: Lao → typed IPA only) and `transcribe_lao()` (explicit stage 1 + Ukrainian adapter). The codebase map documents `MekongPhonIPAResult`, both API paths, test locations, current mainline and research-only scope.
- Added an offline regression that asserts `MekongPhonIPAResult` and `transcribe_ipa` are exported from the package root; it does not download model weights.
- Replaced the stale README schema-6 benchmark summary with schema-8 evidence and current HVULao/Hybrid v2 stress runs. The summary distinguishes dictionary-reference concordance, visible coverage, accepted IPA coverage and no-gold stress measurements; independent adjudicated IPA gold remains 0.
- Exact documentation-complete Verify [#42871983082 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42871983082): **350 Python, 152 Node and 22 Chromium tests passed**; IPA schema, repository data/evidence audit, external-G2P syntax/CLI, locked install, build, generated-data reproducibility and built-page checks passed.
- Mainline Verify [#42872275176](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42872275176) was triggered by the squash merge; its exact-main completion is tracked separately. No engine defaults, model settings, linguistic mappings, inference behavior, browser runtime or Pages artifact changed.

**Acceptance:** public API documentation, package-export regression and README benchmark reconciliation — DONE_VERIFIED (engineering/documentation). No phonetic-accuracy claim is added.


## Input-field placeholder removal — 2026-11-10

The public Lao input no longer displays instructional placeholder text. Its accessible name is now “Текст для аналізу” rather than the visible-language label “Лаоський текст”; the visually hidden label is retained so the textarea remains named for assistive technology. Static and Chromium regressions assert the empty placeholder state and accessible name. This is presentation-only: input IDs, Lao language metadata, examples, engine behavior and output contracts are unchanged. Exact-head Verify [#42885560300 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42885560300) on `777c2e5baa620132b76ddceb323b361aae9b2886`: 350 Python, 161 Node and 23 Chromium tests passed; repository audit, IPA-gold schema, external-G2P syntax/CLI, build, generated-data reproducibility and built-page checks passed. The input-field copy refinement is DONE_VERIFIED. Manual device/screen-reader review remains a separate outstanding item.


## Final input-field verification checkpoint — 2026-11-10

- Verified implementation and documentation head: `17d97f0de2070dabc15774289a26bdbd9b9561bc`.
- Exact-head Verify: [#42885768390 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42885768390): 350 Python, 161 Node and 23 Chromium tests passed; repository data/evidence audit, IPA-gold schema, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks passed.
- Input field has no placeholder attribute or in-field instruction; accessible label is “Текст для аналізу”. No phonology, IPA mapping, engine or model behavior changed.


## Contrast improvement for method buttons — 2026-11-10

The “За вимовою” / “За романізацією” switch had an inactive text contrast of 4.18:1 on its group surface, below the 4.5:1 WCAG AA normal-text threshold. The inactive state now uses a silk surface, darker foreground and a visible border; the active state keeps the dark Mekong fill and silk foreground. Static assertions and a Chromium contrast-ratio test cover both states and selection changes. Exact-head Verify #42888772138 passed on `5a028ce91f5c836c42bbd71153c97a844cbe36cb`; the contrast repair is DONE_VERIFIED.

A related secondary action (“Очистити”) also had insufficient text contrast on the paper background (4.41:1). It now uses `#505D55` text and a `#68716A` border, with static contrast checks against paper and silk. The first Chromium attempt timed out because the results panel was still hidden; the test setup now enters a sample before interacting with the mode switch. Fresh exact-head verification subsequently passed; see the final checkpoint below.

The Chromium test now explicitly waits for the asynchronous results panel to become visible before asserting contrast and switching modes.

A subsequent Chromium run confirmed the contrast thresholds but found the selected romanization button's computed background did not match its selected state. The selected styling now keys directly off `aria-pressed="true"`, keeping visual and accessibility state on one source of truth. Exact-head verification subsequently passed; see the final checkpoint below.

The stylesheet URL now has a new cache key (`20261110-contrast-1`) to prevent stale deployed CSS. The Chromium check also verifies the selected state class and rejects the inactive silk background after toggling.

The latest failure was a test-timing issue: the selected class was present, but the browser assertion read the color during the 150 ms transition. The test now polls the computed background until the selected treatment is applied; stylesheet cache key remains versioned.


## Contrast verification checkpoint — DONE_VERIFIED, 2026-11-10

- Implementation/test head: `5a028ce91f5c836c42bbd71153c97a844cbe36cb`.
- [Verify #42888772138 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/42888772138): 350 Python, 163 Node and 24 Chromium tests passed; repository data/evidence audit, IPA-gold schema, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks passed.
- Method buttons now have AA text contrast in both selected and unselected states, visible control borders, and selected styling driven by `aria-pressed`. Chromium checks computed ratios, selection changes and transition completion. “Очистити” also has improved text and border contrast.
- The stylesheet cache key changed to `20261110-contrast-1`. No linguistic or engine behavior changed. Manual physical-display/device review remains separate.

## Direct Lao romanization → Ukrainian input — 2026-11-15

### Original implementation — merged

**Base main:** bd16bf6eef98ac364d4bde8226187ab2c71d7fb9  
**PR #172:** https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/172  
**Merge commit:** 5717c2fd95c467c48b3909c86252fba5deca0695

- Added a distinct input-mode switch for Lao Unicode and Latin-script romanization. Lao Unicode remains the default and retains its existing IPA-first path.
- Added profile selection: automatic, BGN/PCGN 1966 / CLDR Lao-Latin, and a bounded ALA-LC 2012 profile.
- Direct input reuses the onset–nucleus–coda syllable parser; it is not a character-by-character Latin-to-Cyrillic transliterator.
- BGN/PCGN direct input applies note 4's hyphen rule for medial onsetless syllables. The official example Viangchan is parsed as v + ia + ng / ch + a + n.
- Unsupported and ambiguous fragments remain visible in ⟦…⟧ and mark the result PARTIAL. Direct romanization input never fabricates IPA.
- The UI displays the selected/detected profile, hides the IPA panel for romanization-only input, preserves the original input for copying, and restores the Lao/IPA-first workflow when switched back.

### ALA-LC 2012 conformance correction — follow-up branch

**Base main:** 5717c2fd95c467c48b3909c86252fba5deca0695  
**Branch:** fix/ala-lc-2012-conformance-20261115  
**Verified PR head:** 92d90a3a5dc8cc1f174a52475df2213d29538d00
**Merged main commit:** 3f4e2df2193ffbfad10a68bbdde30dc4f9f8c8f2  
**PR #173:** https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/173 — merged

A review against the complete Library of Congress 2012 table found that the initial bounded normalizer had several inaccurate assumptions. The follow-up corrects them:

- Uses the table's actual vowel spellings: u / ū, uʼ / ūʼ, e / ē, æ / ǣ, oe / ōe, ia / īa, ua / ūa, ai / āi, ao, and am.
- Keeps ny as the ALA-LC palatal-nasal onset; it is no longer rewritten to the BGN/PCGN gn token.
- Automatic profile detection now recognizes the ALA-LC modifier apostrophe in uʼ/ūʼ and the oe spelling, in addition to distinctive diacritics and ny before a vowel.
- Uses profile-specific onset and coda inventories. ALA-LC no longer accepts BGN-only x or gn, nor invalid final spellings s, v, r, and l.
- Uses the ALA-LC final values k, ng, t, p, n, and m; final ວ can be written o after a vowel. The romanized n cannot distinguish an underlying final ນ from parenthesized final ຣ/ລ.
- Distinguishes short u from long ū; the previous u → ou normalization was wrong and has been removed.
- Preserves uncertainty: būak can admit competing syllable divisions without Lao source boundaries and therefore remains PARTIAL. It is not forced into a guessed one-syllable reading.
- Leaves initial ʻ without a Ukrainian target mapping, medial w clusters, some contextual ວ alternations and broader loanword/word-boundary behavior partial.

### Verification — DONE_VERIFIED for follow-up head

PR-head Verify #4080, run 43697779828, on 92d90a3a5dc8cc1f174a52475df2213d29538d00: **SUCCESS**. Post-merge main Verify #4082, run 43697882695, on 3f4e2df2193ffbfad10a68bbdde30dc4f9f8c8f2: **SUCCESS**. GitHub Pages deployment #96, run 43697882717: **SUCCESS**, including the deployed-service smoke test.

- 350 Python tests passed.
- 182 Node tests passed, 0 failed.
- The same 350 Python, 182 Node and 28 Chromium tests passed again on post-merge main.
- 28 Chromium browser tests passed.
- Independent IPA gold corpus schema validation passed (the corpus remains empty).
- Repository data/evidence audit passed.
- External-G2P harness syntax and CLI validation passed.
- Locked browser dependency installation passed.
- Browser build and canonical generated-data reproducibility check passed.
- Real Chromium UI tests against the built site passed.
- Built-page and relative-asset checks passed.

A local clone attempt was unavailable because the execution environment could not resolve github.com. Local tests are not claimed; the exact-head GitHub Actions run supplies the verification evidence.

### Task ledger

| Task | Status | Acceptance / remaining condition |
|---|---|---|
| Direct Latin input UI and separation from Lao/IPA-first mode | DONE_VERIFIED | Merged PR #172; browser workflow tests passed |
| BGN/PCGN standalone conversion | DONE_VERIFIED | Unit/browser fixtures passed; PCGN note 4 boundary rule applied |
| ALA-LC 2012 vowel and positional subset | DONE_VERIFIED | LOC-table-derived mappings and profile-specific tests passed on follow-up head |
| Full ALA-LC contextual conformance | PARTIAL | Initial ʻ, medial w clusters, contextual ວ, and full loanword/word-boundary rules remain incomplete |
| Automatic profile detection | PARTIAL | Heuristic tested; broad real-world false-positive/false-negative corpus still needed |
| Preserve unsupported and ambiguous spans | DONE_VERIFIED | PARTIAL status and visible unresolved fragments covered by tests |
| Avoid invented IPA from romanization | DONE_VERIFIED | IPA panel hidden in direct input mode; no phonetic engine call |
| RTGS-for-Lao profile | BLOCKED | Exact Lao-specific adaptation table and reviewed sample strings required |
| Informal French-style / karaoke / mixed spellings | DEFERRED | Define a stable scope and evidence corpus first |
| Independent linguistic accuracy validation | BLOCKED | Rights-cleared expert-adjudicated reference examples and Lao-specialist review required |
| Manual physical-device and assistive-technology QA | BLOCKED | Human review remains outstanding |

### Evidence and limits

- ALA-LC table: Library of Congress, Lao Romanization Table (2012), registered as SRC-ALA-LC-LAO-2012. The exact table and notes are the basis for the follow-up correction.
- PCGN BGN/PCGN 1966 agreement and 2023 Laos Toponymic Factfile ground the BGN profile and Viangchan example.
- The LDC Lao document lists BGN/PCGN, RTGS and ALA-LC among schemes used for Lao, but the cited section does not provide a complete normative Lao-specific RTGS table. The implemented profiles are not mislabeled as RTGS.
- Automatic profile detection is a convenience heuristic, not a standards classifier. Explicit profile selection is preferred when known.
- Romanization-only input cannot restore tone, vowel length, consonant-class distinctions or other information omitted by the source convention.
- The direct mode is a romanization-to-Ukrainian transcription route, not semantic translation of Lao vocabulary.

**Readiness:** engineering-verified partial prototype, not release-ready as a universal romanization converter. Independent IPA gold remains 0; RTGS, informal variants, full ALA-LC context, specialist review and manual accessibility QA remain outstanding.


## PR #196 merge and branch reconciliation checkpoint — 2026-11-15

- Current `main`: `cce42c07f8cad67881bc422270b7c5f0f566160b`; PR [#196](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/196) merged by squash. Exact-head Verify #4171 / [run 43728217898 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43728217898). Documentation-only; no new runtime deployment or post-merge main run is recorded.
- Fresh branch inventory: 61 non-main refs. Direct romanization-related historical engine/test branches were compared with main; the older snapshots are superseded by current profile validation, ALA-LC crosswalk and unsupported-sequence guard. No unique supported runtime delta was identified for porting. Broad historical branch file-level reconciliation remains PARTIAL; preserve all refs.
- PR #145 remains the only open PR and is non-mergeable; compare is 24 ahead / 322 behind / 13 files, merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`. Do not merge its neural-first CLI default without an owner-approved architecture/specification change.
- No new linguistic mapping was added. The direct-input route remains bounded BGN/PCGN-derived CLDR plus a bounded ALA-LC 2012 subset. Full contextual ALA-LC, RTGS, informal variants, independent adjudicated IPA gold (0 examples), specialist review and manual accessibility QA remain PARTIAL/BLOCKED/DEFERRED as previously recorded.

**Next genuine blockers:** independently adjudicated, rights-cleared Lao reference corpus and Lao-specialist review; explicit architecture decision for PR #145; exact Lao-specific RTGS source table; human device/screen-reader QA. Do not fabricate mappings or promote unsupported ALA-LC sequences to supported.


## Fresh PR and branch inventory — 2026-11-15

- Fresh branch search: **65 refs including `main`** (64 non-main branches). This count includes the current documentation work branch and preserved historical branches. It replaces the 61-ref snapshot in the earlier checkpoint.
- Open PRs: [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145) and [#199](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/199). PR #145 compare against current main: **24 ahead / 324 behind / 13 files changed**, merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`; still diverged and not safe to merge. PR #199 is this documentation update and awaits exact-head Verify.
- The full current 64-branch commit-graph/file-level reconciliation has not been completed; status remains PARTIAL. Previously reviewed direct-romanization snapshots are superseded as recorded. No branches deleted or force-updated.


## Romanization hyphen-crosswalk defect — 2026-11-15

- User-provided rendered example exposed a concrete integration defect in the Lao → CLDR Lao-Latin → Ukrainian secondary route: generated hyphens marking medial onsetless syllables were split as if they were whitespace-delimited source-word boundaries.
- Root cause: `sourceSyllableGroupsForCrosswalk()` creates one syllable group per Lao whitespace/punctuation token, while `analyzeRomanization()` previously split the generated Latin token on hyphens and incremented `sourceGroupIndex` for each fragment. This shifted all later crosswalk alignments and produced false unresolved `⟦…⟧` spans.
- PR [#214](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/214), branch `fix/romanization-hyphen-crosswalk-20261115`, preserves internal hyphens in source-aware parsing, treats them as syllable boundaries without consuming a Lao source syllable, and preserves them in Ukrainian output. Direct Latin-only input keeps its existing hyphen token-boundary behavior. Merged by squash as `afc7dc9ed3890dbac2bbf05b253367a459e8367a`.
- Added regression coverage for `ka-é-kha` with one source-word group containing three source syllables. Updated the earlier source-aware hyphen fixture to the same one-group-per-source-word contract.
- Initial PR CI exposed a malformed regex in the first patch (fixed in the subsequent commit); the next CI run exposed the old test fixture's outdated two-groups-per-hyphen assumption (updated). Final exact-head Verify runs #4243 and #4244 both passed: 350 Python tests, 190 Node tests, static build, generated-data reproducibility, 28 real Chromium tests and built-page/relative-asset checks.
- This correction does not establish independent linguistic accuracy, add a new romanization profile, or recover tone/length omitted by the romanization. The separate IPA-gold, specialist-review, RTGS, full ALA-LC and accessibility blockers remain unchanged.


- Post-merge state: `main` is at `afc7dc9ed3890dbac2bbf05b253367a459e8367a`; compare main..merge commit is identical. Exact-head Verify runs #4243 and #4244 both passed (350 Python, 190 Node, build/data-drift, 28 Chromium, built-page/relative-asset checks). The Pages workflow is configured to deploy changes under `web/**`; a post-merge Pages deployment/live-site smoke result is not independently visible through the available workflow-run listing, so deployment confirmation remains pending.


## Final repository checkpoint after documentation merge — 2026-11-15

- Runtime fix remains squash commit `afc7dc9ed3890dbac2bbf05b253367a459e8367a`; post-merge documentation checkpoint PR #215 is squash commit `63452837ca7bfb1f8381d998bd6be9bf3b39d7a3`. Current `main` is at the latter commit; no runtime changes were introduced by PR #215.
- PR #214 exact-head Verify runs #4243 and #4244 both passed (350 Python, 190 Node, build/generated-data drift, 28 Chromium, built-page/relative-asset checks). PR #215 documentation-only Verify run #4247 passed all configured checks.
- GitHub Pages deployment after the runtime merge is still not independently confirmed from the available Actions listing; prior confirmed deployment #99 is older. The Pages workflow is configured to deploy on pushes to `main` when `web/**` changes, which PR #214 did. Do not claim the live site has been updated until a deployment run or deployed asset hash is confirmed.


## Full Lao motto regression and source-backed CLDR vowel restoration — 2026-11-15

- Generated an independent Lao-script end-to-end fixture from the official Lao PDR motto: `ສັນຕິພາບ ເອກະລາດ ປະຊາທິປະໄຕ ເອກະພາບ ວັດທະນາຖາວອນ`. The source text is corroborated in two government-hosted documents, linked beside the regression in `tests/romanization.test.mjs`.
- Exact CLDR output is `santiphab é-kalad paxathipaait é-kaphab vadthanathav-n`. The test covers the earlier `é-` syllable-boundary alignment issue and the separate final `v-n` sequence where CLDR's contextual transform elides the medial `ອ` vowel.
- The first full-motto CI run (#4262) correctly failed the new test: 190/191 Node tests passed; the last syllable `ວອນ` was not parsed because the source analyzer identified `AWW_MEDIAL`, which was absent from the CLDR crosswalk inventory. This was a real uncovered edge case, not a flaky test.
- Implemented `sourceRestoredVowelCandidate()`: it restores a vowel only for source-aware BGN/CLDR parsing when the source onset maps exactly to the Latin onset, the source coda maps exactly to the Latin coda after the hyphen, and the source vowel ID has one supported nucleus. Added `AWW_MEDIAL → o` as the source-restored nucleus mapping. The candidate is marked `sourceRestoredVowel` for inspectable provenance. Direct Latin-only `vadthanathav-n` remains PARTIAL; no vowel is guessed without Lao source evidence.
- PR [#218](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/218), branch `fix/source-aware-hyphen-regression-20261115`, was squash-merged as `fe435317dcb69cd43f0409ca85e9b617b334a584`.
- Exact-head Verify [#4265](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43753154383) passed: IPA gold corpus structure validation; repository data/evidence audit; 350 Python tests; external-G2P harness syntax/CLI; 191 Node tests; production build; generated-data reproducibility; 28 Chromium browser tests; and built-page/relative-asset checks.
- A second identical Verify run #4266 was triggered by reopening the PR to make the workflow execute; #4265 is already a complete success. No release or deployment claim follows from this test result. GitHub Pages post-merge deployment for this runtime change remains unconfirmed.
- PR #217 was closed as superseded by #218; its branch was left intact. No user branches were deleted. PR #145 remains untouched.
- Scope: this recovers one source-attested, uniquely mapped vowel lost by the provisional CLDR transform. It does not improve direct Latin-only reversibility, restore tone/length, validate IPA, or close the independent gold-corpus and specialist-review blockers.


## GitHub Pages deployment confirmation for the full-motto fix — 2026-11-15

- Retrieved the repository's full Actions run list through the GitHub REST workflow-runs endpoint (the narrower commit-run connector had previously filtered to PR-triggered runs and therefore did not expose the push deployment).
- Pages workflow run [#101 / 43753235467](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43753235467) is a push deployment on main at exact runtime SHA fe435317dcb69cd43f0409ca85e9b617b334a584.
- Both workflow jobs completed successfully: build (locked npm install, browser/application tests, static build, Chromium against the built site, deterministic-only artifact checks, Pages artifact upload) and deploy (Deploy to GitHub Pages and Smoke-test deployed static service).
- The latest mainline Verify run [#4270 / 43753297233](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43753297233) at 827ee0f3f3a81ead1753f901f2b36025998bdc18 also completed with conclusion success.
- Compare fe435317...827ee0f3 confirms main is three commits ahead and changes only README.md, this handoff and docs/romanization-to-ukrainian-matrix.md; there are no runtime changes after the deployed SHA. Therefore the full-motto source-aware hyphen and AWW_MEDIAL recovery code is confirmed deployed on GitHub Pages.
- This closes the deployment-confirmation blocker for PR #218. It does not change the project-wide linguistic evidence blockers: independent adjudicated IPA gold remains 0; full contextual ALA-LC, Lao specialist review, authoritative final Lao national romanization table/RTGS adaptation and manual assistive-technology/device QA remain incomplete.


## PR #220, latest Pages deployment, and browser-Hybrid-v2 retirement reconciliation — 2026-11-15

- PR [#219](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/219) merged documentation reconciliation as `ba6bc5707edf47215c92fbbd3d907d98e96617dd`; exact-head Verify #4273 / run [43755210471](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43755210471) succeeded (350 Python, 191 Node, 28 Chromium, repository/evidence audit, static build and generated-data checks).
- PR [#220](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/220) adds specific source-vowel diagnostics for seven core source IDs without a confirmed CLDR crosswalk: UO_LONG_ALT, UO_LONG_OPEN, OEY, OOY, AEW, AOY and AAJ. These remain PARTIAL; no mapping was guessed. Direct Latin-only behavior is unchanged. Squash merge SHA: `fe1c4a0b8966155b5f22e6cc58ebcb3a33d5bbf9`.
- Exact-head Verify #4280 / run [43755451075](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43755451075) passed: 350 Python tests, 192 Node tests (192/192), 28 Chromium tests, IPA-gold structure validation, repository data/evidence audit, external-G2P harness syntax/CLI, static build, generated-data reproducibility and built-page/relative-asset checks.
- Post-merge main Verify #4281 / run [43755557872](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43755557872) succeeded on the exact main SHA above.
- GitHub Pages deployment #102 / run [43755557855](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43755557855) succeeded on the same SHA. Both build and deploy jobs passed; the deployed static-service smoke test passed. The artifact was explicitly checked to exclude `dist/models`, `dist/web/vendor`, the Hybrid v2 inference bundle and `run-hybrid-v2` controls.

### Corrected website architecture record

- PR [#158](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/158) did merge a browser-local neural Hybrid v2 implementation and deployed it temporarily as Pages run #42776069784.
- On 2026-11-10 it was **retired by explicit owner decision**. Commit [0846e377](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/commit/0846e3773e328643740375947dc24067b3c664dd) simplified the Pages build to static deterministic assets; commit [afa035d](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/commit/afa035d882f2d2e4726e2da4459d467648bd9ba3) removed neural ONNX export/model upload from the Pages workflow. The archived report `docs/research/GITHUB-PAGES-HYBRID-V2-BROWSER-PORT-2026-11-09.md` explicitly records this retirement.
- Current Pages site includes the deterministic `hybrid-deterministic` IPA-first browser engine and the separate romanization mode. It does not include the neural Hybrid v2 panel, ONNX model, WASM inference bundle or model assets. Python Hybrid v2 remains a research/CLI lane. Do not restore the browser neural lane without a new owner decision.

### Branch and PR reconciliation at current main

- GitHub reports 87 branch refs total: `main` plus 86 non-main refs. Compared the 85 pre-existing non-main refs against main SHA `fe1c4a0b8966155b5f22e6cc58ebcb3a33d5bbf9`: 83 are diverged and 2 are behind-only. The active documentation branch for this PR is the 86th non-main ref; its own comparison is `ahead` by 5 commits and 0 behind. The two behind-only refs are `feature/meta-hybrid-v3-multiengine-20261110` and `research/written-evidence-phonology-2026-11-09`.
- Targeted file review found the older numeric-crosswalk and empty-input branches' relevant browser tests already present on main; no port was needed. The old browser Hybrid v2 branch corresponds to merged PR #158 but its implementation was subsequently retired by the explicit owner decision above.
- PR #214, #218, #219 and #220 are merged. PR #217 was closed as superseded by #218; its branch was left intact. PR #145 remains the only open PR and remains blocked pending an owner-level decision on the neural-first CLI/Python default. No branches were deleted.
- Graph comparison is complete; semantic review of all remaining divergent historical branch diffs is still PARTIAL. Do not mass-merge or delete them. Review any branch only when its task is reopened or a specific unique code/data delta is shown to be needed.

**Main at this reconciliation checkpoint (before PR #221):** `fe1c4a0b8966155b5f22e6cc58ebcb3a33d5bbf9`. The PR #221 branch is documentation-only and is compared above. **Readiness:** engineering-verified partial research prototype; not release-ready as a universal, independently accuracy-validated phonetic converter.


## Mainline continuation after PR #221 — 2026-11-15

- Current default branch confirmed from GitHub: `main` at `99d9fd3b5aa443c1a34af9ab9b30a3e51add39a7`. This is the documentation reconciliation merge for PR [#221](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/221); the browser runtime remains at `fe1c4a0b8966155b5f22e6cc58ebcb3a33d5bbf9`, deployed by Pages run [#102](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43755557855). PR #221 introduced no runtime asset changes, so no new Pages deployment is implied.
- PR #221 exact-head Verify [#4284 / run 43756483657](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43756483657) and post-merge main Verify [#4285 / run 43756604470](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43756604470) are recorded as successful. The prior exact-head #4280 / main #4281 / Pages #102 evidence for runtime SHA `fe1c4a0` remains the runtime acceptance evidence.
- PR [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145) remains the only open PR. A fresh compare against current main is **24 ahead / 349 behind / 13 changed files**, with merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`; GitHub reports it non-mergeable. Its neural-first CLI/Python default conflicts with the adopted deterministic-default contract. This requires an explicit owner architecture decision; do not merge, rebase, or silently port it.
- Current branch search returns 87 refs: `main` plus 86 non-main refs. The retained PR #221 source branch compares 8 ahead / 1 behind after merge; the two known behind-only historical refs remain `feature/meta-hybrid-v3-multiengine-20261110` and `research/written-evidence-phonology-2026-11-09`. No branch was deleted or force-updated. Full semantic review of every divergent historical branch remains PARTIAL.
- Targeted ALA-LC branch reconciliation was repeated against current main: `fix/ala-lc-2012-conformance-20261115` (21 ahead / 46 behind), `fix/ala-lc-final-crosswalk-current-main-20261115` (11 / 38), `fix/ala-lc-final-w-crosswalk-20261115` (9 / 39), and `fix/ala-lc-unsupported-vowel-guard-20261115` (5 / 43) are all diverged historical snapshots. Their candidate engine/tests are older or superseded by the current LOC-derived ALA-LC subset, final-`o`/source-aware handling, unsupported-sequence guard and source-vowel diagnostics already on main. No unique runtime delta was ported; all refs remain intact.
- The upstream CLDR source was inspected directly at [Unicode CLDR `Lao-Latin.xml`, blob `abbf1914a169f334dd43b3f00fce186360950b1e`](https://github.com/unicode-org/cldr/blob/abbf1914a169f334dd43b3f00fce186360950b1e/common/transforms/Lao-Latin.xml). It declares `draft="provisional"`, aliases the BGN transform, and contains a TODO for special handling of consonants at word ends. The active rule maps `ວ → v`; the candidate `#ວ → oua` is commented out. It contains no explicit compound glide-vowel rules establishing the project mappings for `UO_LONG_ALT`, `UO_LONG_OPEN`, `OEY`, `OOY`, `AEW`, `AOY` or `AAJ`. Other active single-character rules (for example `ຍ → gn`, `ຽ → ia`, `ເີ → eu`) are not, by themselves, evidence of the intended nucleus/glide decomposition. The seven source IDs therefore remain PARTIAL with fail-closed diagnostics; no mapping was inferred from literal rule concatenation.
- **Current acceptance ledger:** source-aware CLDR hyphen alignment and source-attested `AWW_MEDIAL` recovery are DONE_VERIFIED (scoped engineering behavior); diagnostics for the seven uncovered IDs are DONE_VERIFIED, while their actual crosswalk mappings remain PARTIAL; direct BGN/PCGN is a bounded implemented subset; ALA-LC 2012 remains PARTIAL; Lao RTGS remains BLOCKED; independent adjudicated IPA gold remains 0 and BLOCKED; Lao-specialist sign-off and human device/screen-reader QA remain BLOCKED; browser neural Hybrid v2 remains DEFERRED by the explicit 2026-11-10 owner decision.
- **Readiness:** engineering-verified partial research prototype, not release-ready or independently accuracy-validated. The GitHub Pages site continues to use the deterministic hybrid IPA-first shell plus the separate romanization route; no neural browser inference was restored.


## PR #222 exact-head verification — 2026-11-15

- PR [#222](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/222) branch `docs/post-pr221-checkpoint-and-cldr-evidence-20261115`, exact tested head before this verification note: `d819ef0fd175a40e8ec279dcb9fd7af217439b86`.
- Exact-head Verify [#4286 / run 43760081269 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43760081269): IPA-gold schema validation and repository data/evidence audit passed; **350 Python tests**, external-G2P harness syntax/CLI passed, **192 Node tests**, build and generated-data reproducibility passed, **28 Chromium tests**, and built-page/relative-asset plus deterministic-only artifact assertions passed.
- The branch changes documentation only; no runtime source, registry, model or Pages workflow changed. Pages deployment is not required for this documentation batch.
- Acceptance: CLDR source-rule evidence and current mainline/branch/PR reconciliation are documented and engineering checks pass. The seven actual crosswalks remain PARTIAL; this verification does not establish phonetic accuracy or close specialist, gold-corpus, RTGS, full ALA-LC or manual accessibility blockers.

# Latest continuation checkpoint — 2026-11-16 (ALA-LC Notes 5–10 audit; CI pending)

**Starting main:** `f00064a2cd3564a0eba274c2a4c93b7880416540`.  
**Working branch:** `test/ala-lc-notes5-7-regressions-20261116`.  
**LOC primary source:** [ALA-LC Lao Romanization Table (2012)](https://www.loc.gov/catdir/cpso/romanization/lao.pdf), Notes 5–10.  
**Current branch head at documentation checkpoint:** `84a259f6b35f22dd5e23ef23185c76da1447c3cb`; test and matrix commits precede it.  

## Work completed in this continuation (pending CI)

- Re-read the full LOC table and its contextual Notes 5–10 against the current source-aware direct-input engine, existing test suite, direct-input audit and romanization matrix.
- Added Note 5 regression fixtures for expanded silent-hoa forms `ຫຍ`, `ຫນ`, `ຫມ`, `ຫຣ`, `ຫລ`, `ຫວ`, retaining the underlying onset and expanded source `onsetForm` as separate trace values. The test does not claim that romanization-only text can recover silent `ຫ`.
- Added a Note 7 source-aware fixture confirming ALA-LC's consonant-then-vowel romanized order for a Lao preposed-vowel structure (`kē`, source vowel ID `EE`).
- Added a contract regression that romanization-only output does not synthesize IPA or tone.
- Updated the canonical romanization matrix and direct-input audit with explicit dispositions for Notes 5–10. Notes 6/9/10 remain partial or unsupported; no Ukrainian mapping, pronunciation or tone was invented. Note 8 numeral passthrough is identified as orthographic preservation only.
- No runtime source, target correspondence, generated data, deployment workflow or Pages asset was changed.

## Task ledger

| Workstream | Status | Acceptance / remaining evidence |
|---|---|---|
| LOC Note 4 source-aware `ūa` and final-`o` contexts | DONE_VERIFIED (prior PR #223) | Exact-head and post-merge Verify #4291/#4292; direct-only ambiguous forms remain PARTIAL |
| LOC Note 5 expanded silent-hoa crosswalk regression | PARTIAL — tests added, CI pending | Verify all six underlying onset keys and `onsetForm` provenance on exact PR head; later Lao-specialist review still required |
| LOC Note 7 consonant/vowel order regression | PARTIAL — test added, CI pending | Exact-head CI; broader vowel inventory remains partial |
| LOC Note 6 initial `ʻ` and unsupported nuclei | BLOCKED / fail-closed | Reviewed Ukrainian onsetless target policy and source-aware adapter; until then visible PARTIAL |
| LOC Note 8 numerals | DONE_VERIFIED as passthrough only | Existing numeric passthrough; not a pronunciation or Ukrainian adaptation claim |
| LOC Note 9 word/loanword boundaries and tone omission | PARTIAL | Lexical segmentation and loanword conventions require reviewed corpus; absent tone/quantity are not reconstructed |
| LOC Note 10 cross-syllable double-function consonant | PARTIAL | Source-segmented fixtures and a reviewed cross-syllable romanization adapter; do not infer from the example alone |
| Independent adjudicated IPA gold | BLOCKED | 0 examples; expert annotation/adjudication and rights-cleared source locators required |
| Lao specialist review | BLOCKED | Qualified independent reviewer and documented decisions |
| Lao-specific RTGS | BLOCKED | Authoritative complete Lao adaptation table and reviewed examples |
| Manual accessibility/device QA | BLOCKED | Human screen-reader, keyboard-only and physical-device testing |
| PR #145 architecture proposal | BLOCKED / owner decision | Neural-first proposal remains separate from deterministic-default contract; do not merge blindly |

**Verification:** exact-head CI has not yet been observed at this checkpoint. No test pass is claimed. After CI, update this checkpoint with actual run ID, exact counts and final merge disposition. Runtime deployment is not required for this test/documentation-only batch.

**Readiness:** engineering-verified partial research prototype; not release-ready as a universal Lao romanization-to-Ukrainian converter.

## PR #225 verification and merge reconciliation — 2026-11-16

The preceding checkpoint's “CI pending” statement was written before Actions completed and is superseded by this verified result.

- **PR:** [#225](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/225), `test/ala-lc-notes5-7-regressions-20261116`.
- **Merge:** squash commit `66224de02f76453555dac805cad560a35fb2b925` on `main`.
- **Exact-head Verify #4295:** [run 43840762990 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43840762990).
- **Post-merge main Verify #4296:** [run 43840888440 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43840888440).
- **Both runs:** 350 Python, 198 Node and 28 Chromium tests passed; IPA-gold schema, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks passed.
- **Outcome:** Note 5 and Note 7 engineering regression fixtures are DONE_VERIFIED. No runtime mapping or deployment asset changed. Note 6 initial `ʻ`, Note 9 lexical/loanword boundaries and Note 10 cross-syllable double-function consonants remain PARTIAL/BLOCKED pending a reviewed source-aware implementation and evidence. Independent IPA gold remains 0; specialist and manual accessibility reviews remain open.

**Current main at this reconciliation:** `66224de02f76453555dac805cad560a35fb2b925`. **Runtime checkpoint remains:** `fe1c4a0b8966155b5f22e6cc58ebcb3a33d5bbf9`; no Pages deployment is required for this test/documentation-only work.

## Note 10 example attribution correction — 2026-11-16

The repository previously called `ຄິຼສຕຽນ` the LOC Note 10 example. That was incorrect. The LOC 2012 Note 10 romanized example is `khitsatān` (also repeated in Note 3), but the exact Lao glyph sequence is unresolved: the currently retrievable PDF text extraction and rendered display have not been reconciled, and the preferred Word source is unavailable. The prior exact-form claim `ຫຼັກສາດ` is withdrawn. The earlier attribution of `ຄິດສະຖານ` to the 1997 table is also not asserted because its example glyphs were not independently inspected. The exact syllabic/role analysis remains a specialist question.

The positive/negative unit tests now use `khitsatān` but inject the source syllable roles manually; they are synthetic crosswalk tests, not proof that the browser parser derives the source roles. The PR #231 browser test with `ຄິຼສຕຽນ` is retained only as a mode-separation test (Lao script is rejected in Latin romanization mode). Note 10 automatic source-role derivation remains PARTIAL/fail-closed.

## LOC source-version and Note 9 rule clarification — 2026-11-16

The official [LOC ALA-LC Romanization Tables index](https://www.loc.gov/catdir/cpso/roman) lists Lao (2012) as current and 1997 only as an earlier reference version; earlier versions are explicitly not for current cataloging. The 2012 Note 9 must be implemented as three policy branches, not a generic Lao tokenizer: (1) ordinary Lao words — shortest written form that can stand alone; (2) Pali/Sanskrit loans — the same shortest-form rule; (3) other loans — division in the original language. A lexical resolver therefore needs reviewed per-lexeme origin/lexicalization and original-language boundary evidence. No runtime change is justified until those fields and examples are rights-cleared and Lao-specialist-adjudicated. Added `SRC-ALA-LC-ROMANIZATION-INDEX` and `CLM-ALA-LC-LAO-2012-CURRENT-VERSION`; see the direct-input audit and completion register.

### LOC source DOC retrieval blocker — 2026-11-16

LOC's source-document index says the ALA-LC tables are created from Microsoft Word source files and directs users to copy from those files rather than PDFs. The Lao entry points to `https://www.loc.gov/catdir/cpso/romanization/lao.doc`, but this legacy Word file could not be retrieved by the available web reader (unsupported MS Word content type) or direct download in this session. Its contents remain uninspected. The 2012 PDF text layer clearly exposes Notes 9–10 and remains the inspected rule source; before any implementation copies table data, inspect the authoritative Word source file in a compatible environment. Registry additions: `SRC-ALA-LC-SOURCE-DOCS`, `CLM-ALA-LC-SOURCE-DOC-PREFERRED`.

## Lao-specific romanization / RTGS evidence checkpoint — updated 2026-11-16

The 2025 UNGEGN Working Group report (GEGN.2/2025/26/CRP.26, 13 January 2025) adds a more precise milestone: as of July 2024, Lao PDR was finalizing draft toponymy guidelines, and the Working Group hoped the romanization system would be submitted for consideration at the 2027 UNGEGN Session. This is an expectation, not evidence of finalization, submission, approval, or implementation. The current UNGEGN index places Lao v4.0 (2013-09-24) under "Other languages/scripts", outside the 30 UN-recommended systems. The 2023 Working Group minutes describe ministry feedback and a draft awaiting government approval. The 2025 UN country-name record still uses BGN/PCGN 1966 for the country's formal name only.

Sources and bounded synthesis are registered as `SRC-UNGEGN-APPROVAL-PROCESS-2026`, `SRC-UNGEGN-ROMANIZATION-STATUS`, `SRC-UNGEGN-LAO-DRAFT-2023`, `SRC-UNGEGN-LAO-MINUTES-2023`, `SRC-UNGEGN-LAO-STATUS-2025`, `SRC-UNGEGN-LAO-NAME-2025`, `SRC-PCGN-LAO-FACTFILE-2023`, and `CLM-LAO-ROMANIZATION-STATUS-2025`. Both RTGS rows in the linguistic completion register and the direct-input audit cite this evidence. **Status remains BLOCKED:** no complete authoritative Lao-specific RTGS table or approved Ukrainian adaptation has been established. Thai RTGS must not be silently substituted, and BGN/PCGN 1966 must not be represented as universal phonetic transcription.

---

# Continuation checkpoint — 2026-11-16 (PR #247 exact-head CI reconciled)

- **Default branch:** `main` at `390302db31b56f5842696c2d81a817689635472b`.
- **Working branch:** `docs/correct-loc-note10-source-example-20261116`.
- **Exact-head verification:** Verify #4485 / [run 43957672089 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/43957672089) ran on `29e8e24d9642f8ed985f28077a79456244d09935`. Its single test job completed successfully, including IPA-gold schema validation, repository/data/evidence audit, Python tests, external-G2P harness syntax/CLI, locked browser dependency installation, browser engine tests, build and canonical browser-data generation, generated-data reproducibility, real Chromium UI tests against the built site, and built-page/relative-asset checks.
- **Register refresh:** commit `065fde859931d1bf2630120bef10b1acbc5178a5` records the exact-head evidence in the completion register. The GitHub integration returned no workflow run for this subsequent contents-API documentation commit. Therefore #4485 verifies `29e8e24d...`, not the later register-only commit; no exact-head CI claim is made for `065fde8...`.
- **Branch comparison:** `main...docs/correct-loc-note10-source-example-20261116` is 67 commits ahead / 0 behind, with eight changed files. PR #247 remains open and unmerged. No merge, force-push, branch deletion or Pages deployment was performed.
- **Scope:** documentation/evidence only; no runtime, corpus, model, dictionary or generated artifact changes. No local tests were run.
- **Remaining acceptance:** Note 9 LOC-specific lexical policy, item-level rights and Lao-specialist adjudication; Note 10 automatic source-role derivation; Note 6 Ukrainian target correspondence; independent IPA gold (0 adjudicated examples); qualified Lao-specialist sign-off; authoritative complete Lao-specific RTGS; manual accessibility/device QA; retrieval and inspection of LOC's preferred Word source `lao.doc`.
- **Architecture PR #145:** left open and untouched pending the owner's neural-first versus deterministic-default architecture decision.
- **Readiness:** engineering-verified partial research prototype, not release-ready as a linguistically validated universal Lao-to-Ukrainian converter.



## Continuation checkpoint — Ueda (1994) Vientiane phonology evidence review — 2026-11-16

- **Repository base:** `main` at `390302db31b56f5842696c2d81a817689635472b`.
- **Working branch:** `docs/correct-loc-note10-source-example-20261116`; PR #247 remains open/unmerged. This checkpoint adds research/evidence documentation only.
- **Undermind research:** read the full text of Ueda (1994), *The Phonology of the Vientiane Dialect of Lao*, DOI 10.11435/GENGO1939.1994.106_95. The full-text review and limitations are stored in [the research workspace](https://app.undermind.ai/projects/5603c8d1-3260-4f39-b0d5-8fd6ffa3a081?path=/research/orthographic-parsing-boundaries-2026-11-16.md).
- **Verified linguistic evidence:** Ueda §2.3 reports no phonological consonant clusters in the described Vientiane spoken dialect despite written consonant-letter sequences; written `w` can correspond to /ua/ or no independent segment. Onset/coda inventories are positional and overlap for some consonants. The paper also discusses a five-tone baseline/disputed six-tone analysis and exceptional non-final light syllables.
- **Critical limitation:** this is spoken phonological description, not a deterministic orthographic syllabification algorithm, and its dialect/informant scope is limited. It does not verify the exact Lao glyph sequence in LOC Note 10. No runtime, corpus, model, dictionary or generated artifact changed.
- **Registry:** existing `SRC-UEDA` evidence scope expanded; new `CLM-LAO-ORTHOGRAPHIC-SEQUENCES-NOT-PHONOLOGICAL-CLUSTERS` claim added. The claim is deliberately scoped to central Vientiane spoken phonology.
- **Task ledger:** Vientiane written-sequence/phonological-cluster distinction is `DONE_VERIFIED` as an evidence claim only; orthographic syllabification remains `PARTIAL/TODO`; Note 10 automatic source-role derivation remains `PARTIAL/BLOCKED` pending exact source glyphs and specialist adjudication.
- **Verification before this documentation batch:** Verify #4495 / run 43962638485 — SUCCESS on the then-current prior HEAD `8fa8aefe6759059b04781c0cf1cd49f746c090eb`; all configured workflow jobs passed (IPA-gold schema, evidence/data audit, Python, external-G2P, browser engine, build, reproducibility, Chromium UI and built-page/asset checks). The new commits below require their own exact-head verification; do not carry forward #4495 as exact-head evidence for this checkpoint.
- **No local test execution** is claimed. No merge, force-push, branch deletion or Pages deployment was performed.


## Verification polling checkpoint — 2026-11-16

Verify #4499 / run 43966184173 was observed **in progress** on exact branch HEAD `71c9604040a2187910a6f0ed81c1c17286deb7bd` after the Ueda evidence updates. It supersedes the older #4495 run on `8fa8aefe...` for this branch state. The final handoff synchronization commit follows this checkpoint and requires its own exact-head CI; no local tests are claimed.


## Exact-head verification — 2026-11-16

Verify #4500 / run 43966297408 — **SUCCESS** on exact code-bearing HEAD `3a257848ddecb6d45968eae7cbdc1d2b1fd32dd4`. Every configured job step passed, including Chromium UI and built-page/relative-asset checks. The following documentation synchronization commits update only the completion register and this handoff; their own exact-head workflow run must be checked separately. No local tests are claimed.


## Continuation — Ishida coda discrepancy and fail-closed regression (2026-11-17)

The coda follow-up uncovered a source-internal inconsistency in Ishida (2026-04-28): the prose's explicit final list contains nine letters, the consonant-class chart adds ຢ, and the IPA correspondence table assigns final /j/ to ຍ. The project retains the nine explicit spellings and does not promote ຢ. scripts/audit.py now checks the exact nine grapheme→IPA values; tests/test_grapheme_inventory.py checks the same map and that ກາຢ remains unresolved. The new evidence claim is CLM-LAO-ISHIDA-CODA-CHART-CONFLICT. The /ʔ/ final after short vowels is kept separate as a phonological realization question; codas.csv is not the parser's orthographic coda registry. No runtime or generated data changed. CI must verify this new commit before the regression is marked DONE_VERIFIED.


## Exact-head verification — Ishida coda reconciliation (2026-11-17)

Verify #4525 / [run 44035119603 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44035119603) passed on exact PR head `9b7d39b237a8dfa7e69544a1122ae1c1e2c3514e`. All configured checks passed: independent IPA-gold schema, repository/data/evidence audit, Python tests (including the new nine-coda map and fail-closed `ກາຢ` regression), external-G2P syntax/CLI, locked browser dependencies, browser engine tests, build/canonical browser-data generation, generated-data reproducibility, real Chromium UI tests, and built-page/relative-asset checks. No runtime, corpus, model, dictionary or generated artifact changed. Registry: 81 unique sources / 105 unique claims; no duplicate IDs or missing claim-source references. Branch comparison before this reporting-only sync: 131 ahead / 0 behind `main`; PR #247 remains open/unmerged.


## Exact-head verification — coda reconciliation and reporting sync (2026-11-17)

Verify #4526 / [run 44035383672 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44035383672) passed on exact PR head `843b7695afd983b4dddd573eb570af80a71cbea2`. All configured steps passed: IPA-gold schema, repository/data/evidence audit, Python tests, external-G2P syntax/CLI, locked browser dependencies, browser engine, build/canonical data generation, generated-data reproducibility, real Chromium UI, and built-page/relative-asset checks. This head contains the coda source-conflict claim, nine-item audit invariant, fail-closed ກາຢ regression, and canonical docs/README synchronization. Registry: 81 unique sources / 105 unique claims; no duplicates or missing claim-source references. Branch comparison at this checkpoint: 132 ahead / 0 behind main. PR #247 remains open and unmerged; PR #145 remains open and untouched (24 ahead / 374 behind main; neural-first default conflicts with deterministic-default contract).

## Continuation checkpoint — Lao short-vowel glottal realization (2026-11-17)

- **Starting default branch:** `main` at `390302db31b56f5842696c2d81a817689635472b`.
- **Consolidated integration branch:** `integration/loc-note10-glottal-evidence-20261117`, created directly from that default-branch commit. It ports PR #247's LOC Note 10/coda evidence and PR #248's glottal evidence at file level, without replaying either branch's commit history. Both source PRs remain open pending review of this consolidated result. PR #145 remains open and untouched.
- **Research tools:** inspected the existing Lao Undermind workspace and its Ueda (1994) full-text note; re-read Ueda's PDF; inspected the complete accessible text of Lew (2014) and Cole's 2016 working paper.
- **Finding:** Ueda §1 (p. 96) says short vowels in principle require a coda; §3.2 (pp. 103–104) includes /ʔ/ among nine phonological codas; §5 (pp. 112–113) documents exceptional non-final light CV syllables, mainly /a/, which are unstressed/tone-neutral in ordinary speech and may be read as CVʔ in spelling-based reading. Lew (2014) instead interprets final glottal closure after short vowels in slow, clear speech as redundant suprasegmental marking, not a written coda grapheme. Cole (2016) working paper proposes word-final CVʔ epenthesis as minimal-word repair, while reporting no word-internal epenthesis in one recorded context.
- **Decision:** do not add /ʔ/ to the written coda grapheme inventory and do not insert it after every short vowel. Keep orthographic final letters, phonological /ʔ/, and predictable/epenthetic glottal closure as distinct levels. No runtime, tone, Ukrainian mapping, corpus or generated data changed.
- **Evidence changes:** expanded the existing Ueda and Lew source scopes; registered Cole (2016) as a working-paper source; added scoped Ueda and analysis-dependent glottal-alternation claims; updated the phonology workpack and linguistic completion register. A focused test will ensure the open-short-vowel grapheme parser does not invent a written coda.
- **Exact-head verification:** Verify #4537 / [run 44079440345 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44079440345) passed on `1f59909d7af03d8f4fb0c7c3a2e6ae35f8b842b1`: IPA-gold schema, repository/data/evidence audit, 357 Python tests, external-G2P syntax/CLI, 204 browser-engine tests, build/canonical data generation, generated-data reproducibility, 30 Chromium UI tests and built-page/relative-asset checks. No local test execution is claimed. Verify #4546 / [run 44079888990 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44079888990) passed on parent head `f088fab50ffa4675419b9994d6d76adf79d717de`: 357 Python tests, 204 browser-engine tests, 30 Chromium UI tests, plus IPA-gold schema, repository/data/evidence audit, external-G2P CLI, build, generated-data reproducibility and built-page/relative-asset checks. The next change is verification-report metadata only; a final exact-head CI run will validate it.
- **Acceptance still blocked:** choose an explicit dialect and speech/reading profile; obtain independent Lao-specialist adjudication and source-located positive/negative examples; validate lexical/prosodic word boundaries before any automatic insertion; add independent IPA/phonetic gold. Current readiness remains partial research prototype, not release-ready.

## Controlled PR #247/#248 file-level integration — 2026-11-17

- Created integration/loc-note10-glottal-evidence-20261117 from main (390302db31b56f5842696c2d81a817689635472b), then fast-forwarded the new branch to PR #247's reviewed head before applying the PR #248 evidence delta. The resulting branch remains a descendant of main; no existing branch was force-pushed or deleted.
- Retained PR #247's reviewed commit history by fast-forwarding the integration branch to its exact head; then applied PR #248's eight-file evidence/test delta. Six overlapping files were reconciled explicitly: README paragraph; Ueda/Lew/Cole source rows; two glottal claims; canonical handoff; completion register; branch audit. The phonology workpack and focused glottal test were carried over; PR #247's coda invariant, Note 10 corrections and orthographic segmentation tests remain intact.
- Evidence registry after integration: 82 unique source IDs / 107 unique claim IDs, with no duplicate IDs or missing claim-to-source references.
- Verify #4551 / run 44081456903 passed on integrated code/test head 0f92c143adf896d0e4bc603e9296f20b6a3272f7: 359 Python, 204 browser-engine and 30 Chromium UI tests; IPA-gold schema, repository/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page checks passed. This verifies engineering consistency, not linguistic accuracy.
- Both original PRs remain open and unchanged pending review of this consolidated result. PR #145 remains open and untouched.
- Scope remains evidence/docs/tests only. No runtime, model, dictionary, corpus, generated artifact or Pages deployment changed. Independent IPA gold remains 0; the result is still a partial research prototype.


## PR #249 merge and exact-main closeout — 2026-11-17

- Starting main: `390302db31b56f5842696c2d81a817689635472b`; integrated PR #249 head: `fbb7ac94749cb74bdcabba662e0a4c3bdc0850a0`; merged main: `825d7bf91d756c7abda884e2348a8fdfd82ec31f` (squash).
- PR [#249](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/249) consolidates the reviewed file-level changes from PR #247 and #248. It was not a blind merge: its 13-file diff was inspected, the original PR #247 head is an ancestor, the eight changed paths from PR #248 are represented in the integrated diff, and six overlapping source/documentation paths were reconciled by stable source/claim IDs and explicit content review.
- Exact integrated-head Verify #4557 / [run 44082038728](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44082038728) SUCCESS on `fbb7ac94749cb74bdcabba662e0a4c3bdc0850a0`: IPA-gold schema and repository/data/evidence audit; 359 Python tests; external-G2P syntax/CLI; 204 browser-engine tests; build/canonical data generation; generated-data reproducibility; 30 Chromium UI tests; built-page and relative-asset checks.
- Exact merged-main Verify [run 44083165575](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44083165575) SUCCESS on `825d7bf91d756c7abda884e2348a8fdfd82ec31f`; all configured workflow steps completed successfully. No local tests are claimed; GitHub Actions are the verification evidence.
- PRs #247 and #248 are closed as superseded by #249; comments record the replacement commit. Their original branches are preserved. No force-push or branch deletion occurred. PR #145 remains open and untouched: 24 commits ahead / 375 behind main; its neural-first CLI proposal remains a separate architecture decision and is not merged into the deterministic-default browser system.
- Integrated evidence registry: 82 unique source IDs / 107 unique claim IDs, no duplicate IDs or missing claim-source references.
- Scope: evidence, documentation, audit invariants and regression tests. No runtime mappings, tone rules, corpus labels, model, dictionary, generated artifacts or Pages deployment changed.
- Task ledger: Note 10 source attribution correction = DONE_VERIFIED (source citation/romanized example only; exact Lao glyph sequence and automatic double-role derivation remain PARTIAL/BLOCKED); nine explicit modern coda mappings and fail-closed `ຢ` = DONE_VERIFIED for the documented orthographic profile only; short-vowel glottal realization = PARTIAL/ANALYSIS_DEPENDENT; automatic /ʔ/ insertion = BLOCKED pending dialect/style profile, validated prosodic-word boundaries, independent Lao-specialist adjudication and source-located positive/negative examples; independent IPA gold = 0; empirical accuracy = null.
- Readiness remains an engineering-verified partial research prototype, not linguistically release-ready.


## PR #251 — official LOC Note 10 Word-source verification and mainline closeout — 2026-11-17

- PR [#251](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/251) merged by squash as `8945c94f3a0a6f44f6bdfb6cbad7bdcf99c9402d`, based on main `72a555df57386051321f0f7707923ae61305beed`.
- The official LOC source-document index links the Lao Word file; the file was retrieved as HTTP 200 / `application/msword` and inspected. The current 2012 Notes 3/10 example is `ຄຼິສຕຽນ (khitsatīan)`. The historical 1997 PDF text extraction exposes the romanized example `khitsatian`, but its Lao-script glyphs are corrupted and have not been independently verified from page images. No exact historical Lao spelling is asserted; do not reconstruct it from the romanization. Note 3 identifies `ຼ` as the combining form of ລ and says it is not romanized here. Note 10 states the double-function rule; Note 1 gives ສ initial `s` and final loanword `(t)`, explaining the t+s sequence.
- Source registry records separate 2012 Word and historical 1997 sources; after PR #254/#255 the current registry contains 84 unique sources / 110 unique claims, no duplicate IDs, malformed CSV rows or missing claim-source references.
- Positive/negative ALA-LC romanization fixtures corrected from `khitsatān` / `AA` to `khitsatīan` / `IA_LONG`; expected output `к'ітсатіан`. The fixture still injects source syllable roles explicitly. It is not a test of automatic Lao source-role derivation.
- Exact PR-head Verify #4611 / [run 44085447163](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44085447163) SUCCESS on `21c011e71ef11be8fe6d670a2aa4470e5d81a81c`: 359 Python, 204 browser-engine and 30 Chromium UI tests; IPA-gold schema, repository/data/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page/relative-asset checks passed.
- Exact merged-main Verify [run 44086036717](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44086036717) SUCCESS on `8945c94f3a0a6f44f6bdfb6cbad7bdcf99c9402d`; every configured step completed successfully. No local tests are claimed; GitHub Actions are the verification evidence.
- **Corrected status:** exact current 2012 Word-source example is DONE_VERIFIED as source evidence; the historical 1997 romanized example is PARTIAL because its Lao glyphs remain unverified; supplied-role romanization crosswalk is DONE_VERIFIED as an engineering fixture only; automatic Lao source-role derivation remains PARTIAL/BLOCKED; full Note 10 conformance remains PARTIAL. The browser input `ຄິຼສຕຽນ` is only Latin-mode separation and is not the exact LOC spelling `ຄຼິສຕຽນ`.
- No runtime, IPA, pronunciation, tone, model, corpus, dictionary, generated artifact or Pages deployment changed. Short-vowel /ʔ/ remains analysis-dependent; no unconditional insertion; independent IPA gold=0; empirical accuracy=null. Repository remains an engineering-verified partial research prototype, not linguistically release-ready.

## External Lao syllabifier candidate — 2026-11-17

- Inspected Matthias Bethke's Lingua::LO::NLP source at pinned commit c2b0f8a94de1bb78a4927086e644ef87b1572c98 (CPAN v1.0.3; Syllabify.pm declares v1.0.1; Artistic License 2.0, GPL Compatible).
- Its Phissamay-derived regex admits foreign X9 consonants only when followed by X10_3 (U+0E4C LAO CANCELLATION MARK); X8 end consonants exclude ສ. The current LOC Word form ຄຼິສຕຽນ has no U+0E4C, so this code does not provide an evidenced automatic Note 10 source-coda role for ສ. This is a bounded static inspection, not a runtime result.
- Attempted git clone --depth 1 https://github.com/mbethke/Lingua-LO-NLP.git; it failed with Could not resolve host: github.com. The candidate was not executed or imported; no source code was copied. No license-compatibility determination was made.
- Registry added: SRC-BETHKE-LINGUA-LO-NLP-2017; claim added: CLM-LAO-BETHKE-SYLLABIFIER-NOTE10-LIMIT. No runtime, IPA, model, corpus, dictionary or generated data changed.
- Task ledger: candidate static review = DONE_VERIFIED; candidate runtime comparison = BLOCKED by source acquisition/network; LOC Note 10 automatic source-role derivation = PARTIAL/BLOCKED; independent IPA gold = 0; empirical accuracy = null.

## PR #254 merge and exact-main closeout — 2026-11-17

- PR [#254](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/254) merged by squash as `ca64158ce0b6d92ef0a01956f16ed941277bf446`, based on main `433a8c83b181fa56b679ccd0bfcf44e96069736a`.
- The PR adds one pinned software source and one bounded research claim for Matthias Bethke's Lingua::LO::NLP. Static inspection found X9 includes ສ only with X10_3/U+0E4C, while X8 excludes ສ; the current LOC Word form ຄຼິສຕຽນ has no U+0E4C. This does not demonstrate the shared coda/onset role required by Note 10.
- Exact PR-head Verify #4668 / [run 44088848659](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44088848659) SUCCESS on `bdec4631789b4f1c80e669f3eb0371804e948f80`. Exact merged-main Verify #4670 / [run 44089165636](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44089165636) SUCCESS on the exact merge SHA. All configured steps passed: IPA-gold schema, repository/data/evidence audit, Python tests, external-G2P syntax/CLI, browser-engine tests, build, generated-data reproducibility, Chromium UI and built-page/relative-asset checks.
- CSV registry integrity after merge: 84 unique source IDs and 110 unique claim IDs; no duplicate IDs or malformed nonblank rows.
- The external package was not executed because `git clone` failed with `Could not resolve host: github.com`; no code was copied or imported. No project-license compatibility determination was made.
- PR #254 changed evidence registries and research/matrix/handoff/audit docs only. No runtime, IPA, tone, model, corpus, dictionary, generated artifact or Pages deployment changed. The previous branch `research/bethke-syllabifier-note10-2026-11-17` remains preserved; the integrated mainline branch was `research/bethke-syllabifier-note10-mainline-2026-11-17`.
- Task ledger: candidate static source review = DONE_VERIFIED; exact candidate runtime comparison = BLOCKED by source acquisition/network; LOC Note 10 automatic source-role derivation = PARTIAL/BLOCKED; exact-source parser guard remains fail-closed; independent IPA gold=0; empirical accuracy=null. PR #145 and issues #9/#99 remain open and untouched. Readiness remains an engineering-verified partial research prototype, not linguistically release-ready.

## PR #255 merge and exact-main closeout — 2026-11-17

- PR [#255](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/255) merged by squash as `d8314fc527a9e246df9b22ca570a533ff9122679`, based on main `ca64158ce0b6d92ef0a01956f16ed941277bf446`.
- PR #255 is a documentation-only closeout of PR #254. It updates the README, master handoff, linguistic completion register, direct-input audit and branch audit with the exact PR-head and merged-main verification evidence.
- Exact PR-head Verify #4671 / [run 44089568451](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44089568451) SUCCESS on `38e42b3d835b110ebeda494ca9dcd65940eb0b3d`. Exact merged-main Verify #4672 / [run 44089755616](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44089755616) SUCCESS on `d8314fc527a9e246df9b22ca570a533ff9122679`; all configured steps passed.
- PR #254's static assessment remains bounded: Bethke's X9 requires X10_3/U+0E4C and X8 excludes ສ; exact LOC Word input has no U+0E4C. The package was not executed due DNS and no code was imported.
- Registry integrity remains 84 unique source IDs / 110 unique claim IDs. No runtime, IPA, tone, model, corpus, dictionary, generated artifacts or deployment changed. Independent IPA gold=0; empirical accuracy=null.
- PR #145 remains the only open PR; issues #9 and #99 remain open. No expert outreach, annotation, neural-first architecture decision, release or deployment was made.

## LOC 1997 glyph provenance correction — 2026-11-17

- Corrected an overclaim inherited from the earlier Note 10 follow-up: the 1997 LOC PDF text extraction exposes romanized `khitsatian`, but its Lao-script glyphs are corrupted and have not been independently verified from page images. No exact 1997 Lao-script form is asserted. The completion-register row is now `PARTIAL / glyph evidence limited`.
- The current 2012 Word-source example remains `ຄຼິສຕຽນ (khitsatīan)`. Do not reconstruct the historical 1997 glyph sequence from its romanization or treat the two edition examples as exact script equivalents.
- The direct-input audit and evidence registry already state this limitation; the matrix remains aligned. This is a documentation/evidence correction only. No runtime, IPA, corpus, model, dictionary or generated artifact changed.
- Current evidence registry: 84 unique source IDs / 110 unique claim IDs. Automatic Note 10 source-role derivation remains PARTIAL/BLOCKED; independent IPA gold=0; empirical accuracy=null.

## Bethke pinned-source retrieval follow-up — 2026-11-17

The pinned `Lingua::LO::NLP` source at `c2b0f8a94de1bb78a4927086e644ef87b1572c98` was retrieved through the GitHub repository API, despite the earlier `git clone` DNS failure. Static inspection of `Data.pm` confirms `x8` excludes ສ and `x9` admits ສ only paired with U+0E4C LAO CANCELLATION MARK; the current LOC Word form `ຄຼິສຕຽນ` has no U+0E4C. `get_syllables()` silently drops invalid fragments; `get_fragments()` preserves them. The package was not executed because `Lingua::LO::NLP::Syllabify` is not installed in the local Perl environment and direct container network access still fails DNS. No code was copied/imported and no license compatibility determination was made. Static source review = DONE_VERIFIED; runtime comparison = BLOCKED; Note 10 automatic role derivation = PARTIAL/BLOCKED.


## Orthographic candidate lattice prototype — 2026-11-17

- Starting main: `18bf4fed76fd9f7458fe2b4b28b512ccfaf4045d`; working branch: `feat/orthographic-candidate-lattice-20261117`.
- Added `src/lao_ukrainian/orthographic_lattice.py`: enumerate current-recognizer syllable candidates as edges between NFC code-point offsets; prune edges not on any complete path; classify zero/one/multiple complete paths; cap path count at 2; expose the unique path only when unique.
- Added `tests/test_orthographic_lattice.py` for dead-branch pruning, ambiguity preservation, no-path behavior, path-count saturation, a common Lao multisyllabic token, exact LOC Note 10 fail-closed behavior, one-token input and NFC offset contract.
- This is a separate inspection API. It does not change `segment_syllables()`, production output, IPA, tone, romanization, or generated artifacts. It does not implement the complete historical Berment grammar or overlapping shared-coda/onset roles.
- Added `docs/audits/current/ORTHOGRAPHIC-CANDIDATE-LATTICE-2026-11-17.md` with evidence scope and acceptance limits. Candidate graph implementation is pending exact-head CI; local test execution is not available in this environment.
- Acceptance still requires modern source-located orthographic examples, adversarial Unicode/loanword cases, specialist adjudication, and a separate representation if shared grapheme roles overlap. LOC Note 10 automatic source-role derivation remains PARTIAL/BLOCKED; global ambiguity resolution remains BLOCKED/evidence-limited.


## Berment convergence points and ambiguity eyes — 2026-11-17

- Primary source: Berment (2004), printed pp. 132–133 and 145–148, thesis PDF https://www.tagmatica.fr/doc/these-vincent-berment.pdf. The thesis defines syllable candidates as text-position edges, complete segmentations as start-to-end paths, dead edges, convergence offsets, and ambiguous “eyes” between consecutive convergence points. Its longest-candidate selection is a local UI heuristic, not a global linguistic resolver.
- p. 145 gives the historical ambiguity example ແຂກະ with one-syllable and ແຂ + ກະ analyses. The current recognizer has not yet been shown to support the one-syllable candidate; do not claim this example is implemented.
- Extended `orthographic_lattice.py` to return convergence offsets and ambiguity eyes using exact internal DAG path counts (only a capped 0/1/2+ count is exposed); no segmentation paths are enumerated. Added tests for one eye, two eyes separated by a convergence point, and unique-path convergence.
- New branch: `feat/orthographic-ambiguity-eyes-20261117`, based on candidate-lattice PR #259 merge `2655a336c0a20782d863b2239bdd7a0c445151db`. Exact-head Verify pending. No local test execution claimed.
- This remains an analysis API over the current recognizer; no production segmentation, IPA, tone, Ukrainian mapping, corpus, model, or generated artifact changed. LOC Note 10 shared-role parsing remains PARTIAL/BLOCKED; independent IPA gold=0; empirical accuracy=null.


## PR #261 merge and exact-main verification — 2026-11-17

- PR [#261](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/261) merged by squash as `727d0bed21176a5a38ef2f69a3d18b17d2b7eba2` on main.
- Exact PR-head Verify #4707 / [run 44116446520](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44116446520) SUCCESS. Exact merged-main Verify [run 44116681301](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44116681301) SUCCESS.
- Merged-main verification: 368 Python tests passed; 205 browser-engine tests passed; 30 Chromium UI tests passed; evidence/data audit reported 84 sources and 111 claims; IPA-gold schema, external-G2P syntax/CLI, build, canonical data generation, generated-data reproducibility and built-page/relative-asset checks passed.
- Deterministic rule-profile benchmark [run 44116680781](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44116680781) SUCCESS. Three-engine held-out benchmark [run 44116681109](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44116681109) SUCCESS. The two 1k-row stress workflows were still running at closeout: [HVULao three-engine run 44116681468](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44116681468) and [Hybrid v2 run 44116682333](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44116682333). These are separate model/stress benchmarks, not failures of the orthographic-lattice verification.
- Final main SHA at this checkpoint: `727d0bed21176a5a38ef2f69a3d18b17d2b7eba2`. No production segmentation, IPA, tone, Ukrainian mapping, corpus, model, or generated artifact changed. Independent IPA gold remains 0; empirical accuracy remains null.


## Open PR #145 reconciliation against current main — 2026-11-17

- Compared PR #145 branch `feat/mekongphon-first-stage` (head `a70769d7005e40e15b68a3df181cadbfa4cce51f`) with current main `2809fcca27ab66be2931db0176be54ff858f4c8f`: the branch has 24 commits ahead and 398 commits behind, with a merge base at `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`. It is not safe to merge wholesale.
- The stage-1 API proposed by that PR (`MekongPhonIPAResult`, `MekongPhonEngine.transcribe_ipa()`, public `transcribe_ipa()`) is already present on current main, along with immutable model revisions, no-silent-fallback behavior, and the neural adapter tests. This functionality was preserved; no duplicate implementation was ported.
- The material unresolved behavioral delta is making the neural tonal engine the CLI default and making `--to-ukrainian` an explicit opt-in. Current main intentionally keeps `--engine rules` as the CLI default and neural engines explicit. That default switch is an architecture/product decision, not a routine merge conflict; no such change was authorized in this execution.
- PR #145 remains OPEN and untouched. Its branch is not rebased or force-pushed. The current stage-1 API is retained, and the deterministic-first CLI contract remains unchanged pending an explicit architecture decision.


## Final benchmark and branch checkpoint — 2026-11-17

- Current main before this documentation closeout: `a48cf051fa4a3e08f1f0b949e305f5aeb1f82c21`. PR #263 reconciled PR #145 against main and was merged as this SHA.
- PR #259 (candidate lattice) merged as `2655a336c0a20782d863b2239bdd7a0c445151db`; exact-main Verify #44106272110 SUCCESS. The HVULao 1k three-engine benchmark's first attempt failed only because GitHub's public API returned HTTP 403 rate limiting; retry run #44106272082 SUCCESS. Hybrid v2 1k run #44106272188 SUCCESS; 100-word three-engine run #44106272140 SUCCESS; deterministic profile run #44106272424 SUCCESS.
- PR #261 (convergence points / ambiguity eyes) merged as `727d0bed21176a5a38ef2f69a3d18b17d2b7eba2`; exact PR-head Verify #44116446520 and exact-main Verify #44116681301 SUCCESS. Merged-main verification: 368 Python, 205 browser-engine and 30 Chromium UI tests; IPA-gold schema, data/evidence audit, external-G2P syntax/CLI, build, generated-data reproducibility and built-page checks passed. Data audit: 84 sources / 111 claims.
- All main benchmarks on the PR #261 merge SHA completed SUCCESS: deterministic profile #44116680781; 100-word three-engine #44116681109; HVULao 1k three-engine #44116681468; Hybrid v2 1k #44116682333.
- PR #262 (candidate lattice verification closeout) merged as `2809fcca27ab66be2931db0176be54ff858f4c8f`. PR #263 (PR #145 reconciliation) merged as `a48cf051fa4a3e08f1f0b949e305f5aeb1f82c21`.
- PR #145 is the only remaining open PR. It is 24 commits ahead / 398 behind main. Its typed IPA stage-1 API already exists in main; its remaining material change is neural-first CLI default and explicit `--to-ukrainian`, which conflicts with the current deterministic-first CLI contract. It remains untouched pending an explicit architecture decision.
- Issues #9 and #99 remain open. The pinned `lao2ipa==1.0.0` diagnostic harness already records package version, Python/platform, source revision, fixture and harness hashes, NFC policy, raw outputs and a SHA-256 sidecar; however, its 37 engineering fixtures are not independent gold. Rights-cleared source-attributed lexical sample and expert review of tone/segmental mismatches remain outstanding. Issue #99 requires two independent Lao annotators, an adjudicator and curator; no recruitment or annotation is claimed.
- Readiness remains an engineering-verified research prototype, not linguistically release-ready. Independent IPA gold=0; empirical accuracy=null; automatic LOC Note 10 source-role derivation PARTIAL/BLOCKED; modern Lao grammar and specialist review remain open.


## Post-closeout live-main recheck — 2026-11-17

- Rechecked the repository default branch after the prior closeout. main remains at 28f06be855306e272268309361fe1a850bb8b8b6; there were no intervening commits or newly opened PRs.
- PR #264 is merged as 28f06be855306e272268309361fe1a850bb8b8b6. The exact-main Verify workflow #44118815287 (https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44118815287) completed SUCCESS on that exact SHA.
- The only open PR remains #145. Its typed IPA stage-1 API is already present on main; its remaining neural-first CLI-default change is an architecture decision and remains deferred. The PR branch is preserved without rebase, force-push or merge.
- Research issues #9 and #99 remain open: the former still needs a rights-cleared, source-attributed comparison sample and expert review; the latter still needs two independent annotators, an adjudicator and a curator. Independent adjudicated IPA gold remains 0.
- The final engineering checkpoint is unchanged: engineering-verified research prototype, not linguistically release-ready. No new linguistic claims, corpus records, IPA gold, or runtime behavior were added during this recheck.


## Continuation — ICANN/Lao Script Generation Panel cross-check of ຢ coda role (2026-11-17)

- Starting main: 26107201f2db68cb8b1c0f53f99f49200f570156; dedicated documentation/evidence branch: research/icann-lao-coda-role-crosscheck-20261117.
- Reviewed the official 2017 Lao Script Generation Panel proposal, Version 3.1, at https://www.icann.org/en/system/files/files/proposal-lao-lgr-31jan17-en.pdf. Section 5.1 (printed p. 4) explicitly lists 14 final consonant graphemes and excludes ຢ. Appendix C (printed p. 23) is credited to the Lao Text-to-Speech team at the e-Government Center of the Ministry of Posts and Telecommunications and maps initial /j/ to ຢ and final /j/ to ຍ.
- This is independent cross-source support for withholding ຢ as a coda, consistent with Ishida's explicit final-position list and IPA correspondence table. It does not establish a universal modern coda inventory: the ICANN document is scoped to DNS root-zone labels, has a broader 14-item orthographic final set including ຊ ທ ຟ ສ ລ, and describes historical Indic-loan spelling reforms.
- Updated existing source SRC-ICANN-LAO-PROPOSAL-2017, added scoped claim CLM-LAO-ICANN-CODA-ROLE-SCOPE, and cross-referenced CLM-LAO-ISHIDA-CODA-CHART-CONFLICT. Updated the source guide, tone–rhyme matrix and linguistic completion register in place.
- No parser, inventory, IPA, tone, Ukrainian mapping, corpus, model, dictionary or generated artifact changed. Existing nine-item modern profile and fail-closed spelling ກາຢ remain unchanged. The broader profile reconciliation remains PARTIAL pending a modern spelling authority and Lao-specialist review.
- Exact-head Verify [#44145883693](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44145883693) and duplicate workflow [#44145911419](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44145911419) both completed SUCCESS on source/evidence head `7e6efba976d1a7b91934ca2e6ebc31dce92932f7`: 368 Python tests, 205 browser-engine tests and 30 Chromium UI tests passed; IPA-gold schema, repository/data/evidence audit, external-G2P syntax/CLI, build, canonical data generation, generated-data reproducibility and built-page/relative-asset checks passed. Audit reported 84 sources / 112 claims. This verifies registry integrity and documentation consistency only; no linguistic accuracy or new runtime behavior is established.


## PR #266 merge and exact-main verification — 2026-11-17

- PR #266 (ICANN/Lao Script Generation Panel coda-role cross-check) merged by squash as `943c395fe8115972b18245a3a62db466b69976b5`.
- Exact merged-main Verify [#44146512167 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44146512167) on the same SHA. All configured checks passed: 368 Python tests, 205 browser-engine tests, 30 Chromium UI tests; IPA-gold schema, repository/data/evidence audit, external-G2P syntax/CLI, build, canonical data generation, generated-data reproducibility and built-page/relative-asset checks. Evidence audit: 84 sources / 112 claims.
- The evidence supports withholding `ຢ` as a coda in the scoped modern profile, but the ICANN 14-item set remains DNS-label-specific. No parser inventory, runtime behavior, IPA, tone, Ukrainian mapping, corpus, model or generated artifact changed.
- Current open PR inventory remains #145 only; its neural-first CLI default is still deferred pending architecture decision. Issues #9 and #99 remain open for independent comparison evidence and human IPA gold acquisition.
- Final engineering state remains an engineering-verified research prototype, not linguistically release-ready; independent IPA gold = 0 and empirical accuracy = null.


## PR #267 merge and exact-main closeout — 2026-11-17

- PR #267 (documentation closeout for the ICANN coda cross-check) merged to main. The current main HEAD is `899c911b2ab48b4be722757da38ea0032c55d1d8`.
- Exact-main Verify [#44147127249 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44147127249) on that exact HEAD: 368 Python, 205 browser-engine and 30 Chromium UI tests passed; IPA-gold schema, repository/data/evidence audit (84 sources / 112 claims), external-G2P syntax/CLI, build, canonical data generation, generated-data reproducibility and built-page/relative-asset checks passed.
- The PR #266 evidence and PR #267 closeout are documentation/evidence changes only. The modern nine-item coda profile, fail-closed `ຢ` behavior, runtime, IPA mappings, tone logic, Ukrainian adaptation, corpus, models and generated artifacts remain unchanged.
- Before this documentation closeout, the only pre-existing open PR was #145. This closeout is tracked in PR #268. A fresh compare against current main shows #145 is 24 commits ahead / 403 behind; the stage-1 typed IPA API is already present on main. Its remaining neural-first CLI-default and explicit second-stage proposal conflicts with the deterministic-first contract and remains deferred. Do not wholesale merge/rebase it without an architecture decision.
- Issues #9 and #99 remain open. Issue #9 still needs a rights-cleared, source-attributed comparison sample and expert review of the 31 tone-convention and 6 non-tone diagnostic differences. Issue #99 still needs an approved convention sheet, two independent annotators, a separate adjudicator, curator, private blind intake and a 30-item pilot. Independent gold remains 0; accuracy remains null.
- No branches were deleted, force-pushed, or rebased. Readiness remains an engineering-verified partial research prototype, not linguistically release-ready.


## PR #268 verification and merge closeout — 2026-11-17

- PR #268 merged by squash as `e7efceaf3de92752c27e270f5a1717ca43252b3f`; merged main now points to that SHA.
- Exact PR-head Verify [#44151626260 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44151626260) on `c1d8e5820c83ece3780cd02bf4c01b3fcf423381`. The workflow passed IPA-gold schema, repository/data/evidence audit, Python tests, external-G2P syntax/CLI, locked npm install, browser-engine tests, build/canonical data generation, generated-data reproducibility, Chromium UI tests, and built-page/relative-asset checks.
- The exact-head workflow resolved the earlier status-visibility gap. The local shallow clone attempt had failed because the container could not resolve `github.com`; no local test execution is claimed. Hosted exact-head CI provided the required verification.
- PR #268 changed only README, master handoff and branch-consolidation audit. No runtime, coda inventory, IPA, tone, Ukrainian mapping, corpus, model, generated artifact or deployment changed.
- Current pre-existing open PR remains #145 (24 ahead / 403 behind main). Its typed stage-1 IPA API is already on main; the remaining neural-first CLI default remains deferred pending an explicit architecture decision. Issues #9 and #99 remain blocked on independent rights-cleared comparison evidence and human IPA gold acquisition. Gold=0; empirical accuracy=null.
- No branches were deleted, force-pushed or rebased. Repository readiness remains an engineering-verified research prototype, not linguistically release-ready.


## PR #269 verification and merge closeout — 2026-11-17

- PR #269 (closeout of PR #268's exact-head verification) merged by squash as `cb73873c84d86f1f09905dbcb5e14bbfb3149e08`.
- Exact PR-head Verify [#44151960521 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44151960521) on `687d0756f3f2f3ff77b654d0e29806e044425251`. IPA-gold schema, repository/data/evidence audit, Python tests, external-G2P syntax/CLI, locked npm install, browser-engine tests, build/canonical generation, generated-data reproducibility, Chromium UI tests and built-page/relative-asset checks all passed.
- PR #269 changed only README, master handoff and branch audit. It records PR #268's squash merge and successful exact-head Verify; no runtime, linguistic inventory, IPA, tone, Ukrainian mapping, corpus, model, generated artifact or deployment changed.
- Open PR inventory remains #145 only. It is 24 commits ahead / 403 behind the latest main at the time of reconciliation; the typed stage-1 IPA API is already present, while the neural-first CLI default remains deferred pending an explicit architecture decision. Issues #9/#99 remain blocked on independent rights-cleared comparison evidence and human IPA gold acquisition. Gold=0; empirical accuracy=null.
- No branches were deleted, force-pushed or rebased. Readiness remains an engineering-verified research prototype, not linguistically release-ready.


## Live-main continuation checkpoint — 2026-11-17 (post-PR #271)

- Starting main and current main at this checkpoint: e5d47c422f7105112a0240129fcd19a57a1a9b45. The latest commit is the README verification-reference clarification; no implementation change followed the previously recorded PR #270 closeout.
- Exact-main Verify #4748 / [run 44152726150 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44152726150) ran on this exact SHA. All configured steps completed successfully: IPA-gold schema, repository/data/evidence audit, Python tests, external-G2P harness syntax/CLI, locked browser dependency install, browser-engine tests, canonical browser-data build, generated-data reproducibility, Chromium UI tests, and built-page/relative-asset checks. The run does not create IPA gold or establish linguistic accuracy.
- Open inventory: PR #145 only; research issues #9 and #99 remain open. PR #145 was freshly compared against this main: 24 commits ahead / 407 behind, merge base c0d7218da907dbe0bae6cadb42824ca0cd09b83a. Its typed IPA stage-one API is already present in main. The remaining material change is the neural-first CLI default and explicit --to-ukrainian second stage, which conflicts with main's deterministic-first CLI contract. Keep PR #145 open and untouched pending an explicit architecture decision; do not merge/rebase its divergent branch wholesale.
- Existing bounded engineering work is preserved: typed IPA boundary; orthographic candidate DAG with dead-edge pruning, convergence offsets and ambiguity eyes; fail-closed handling for unresolved LOC Note 10 input; scoped nine-final profile with conservative ຢ treatment. None implies a complete modern orthographic grammar.
- Current task ledger: DONE_VERIFIED — engineering APIs and configured CI gates listed above; PARTIAL — modern orthographic grammar, external-G2P comparison, manual assistive-technology/device QA; BLOCKED — independent adjudicated IPA gold (0 records; issue #99 human acquisition), LOC Note 10 shared coda/onset role derivation (specialist/source evidence), and rights-cleared independent comparison sample plus expert mismatch adjudication (issue #9); DEFERRED — neural-first CLI default (PR #145 architecture decision). Empirical linguistic accuracy remains unmeasured/null.
- Local clean-clone/test attempt was made but failed before checkout because the container could not resolve github.com. No local test result is claimed; hosted exact-main CI is the available verification evidence.
- No source code, phonological mapping, IPA labels, corpus, model, dictionary, generated artifact, deployment or external setting changed in this checkpoint. No existing branch was deleted, force-pushed or rebased.
- Readiness: engineering-verified research prototype; not linguistically validated or release-ready. The next genuine acceptance dependencies are expert-approved modern orthographic/source-role evidence, rights-cleared independent sample and the human IPA gold pilot.


## PR #272 verified merge closeout — 2026-11-17

- PR #272 (documentation-only live-main ledger refresh) was squash-merged after its exact-head Verify run #4749 / [44167297418](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44167297418) completed SUCCESS on head `7c809897424f806357c84b14804bb63e3a00babc`. All configured steps passed: IPA-gold schema, repository/data/evidence audit, Python tests, external-G2P harness syntax/CLI, locked browser dependency install, browser-engine tests, canonical browser-data build, generated-data reproducibility, Chromium UI tests and built-page/relative-asset checks.
- Merge commit and new main: `4488a486886a1aab7fef761cabaf53908d3828f5`. The post-merge push Verify run #4750 / [44169797981](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/44169797981) also completed SUCCESS on that exact main SHA, including the same configured gates.
- PR #272 changed only the master handoff, linguistic completion register and branch consolidation audit. No code, linguistic mapping, IPA label, corpus, model, dictionary, generated artifact, or deployment changed.
- Current open PR inventory is only #145. A fresh comparison against new main shows #145 is 24 commits ahead / 408 behind (merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`). Its typed IPA stage-one API is already on main; its neural-first CLI default / explicit `--to-ukrainian` remains a divergent architecture decision. Leave it open and do not merge/rebase wholesale.
- Research issues #9 and #99 remain open. Issue #9 has a pinned/reproducible `lao2ipa==1.0.0` 37-fixture diagnostic and an additional screened `Lingua::LO::NLP` candidate, but no independent source-attributed sample or qualified review. Issue #99 still has no approved convention, recruited annotators/adjudicator, or IPA gold; gold=0 and empirical accuracy=null.
- Local clean-clone verification remains blocked before checkout by DNS resolution of `github.com`; all reported passing test evidence above is hosted CI. No branch was deleted, force-pushed or rebased. Readiness remains an engineering-verified research prototype, not linguistically validated or release-ready.


## Lingua::LO::NLP independent baseline re-screen — 2026-11-17

- Rechecked the candidate against primary MetaCPAN documentation: `Lingua::LO::NLP` v1.0.3 (released 2017-11-13; Perl 5 license) implements Lao syllable segmentation, syllable analysis and experimental IPA romanization. It is a separate implementation candidate, not an adjudicated reference or gold standard.
- Primary references: distribution/version/license https://metacpan.org/pod/Lingua::LO::NLP ; syllabifier contract https://metacpan.org/pod/Lingua::LO::NLP::Syllabify ; IPA adapter https://metacpan.org/pod/Lingua::LO::NLP::Romanize::IPA .
- Critical input-preservation caveat: `get_syllables` / `split_to_syllables` may silently discard whitespace, non-Lao fragments and invalid fragments. Any mixed/adversarial comparison must use `get_fragments` and retain all fragments. The implementation is regex-based and follows a syllabification-for-line-breaking approach; its IPA output is explicitly experimental. NFC and optional normalization can compose Lao vowel sign AM and reorder tone marks/vowels, so raw and normalized forms must be captured separately.
- Execution status: local Perl 5.40.1 exists, but downloading the pinned CPAN v1.0.3 archive was blocked because `cpan.metacpan.org` could not be resolved by the execution environment. No runtime execution, output, score, or accuracy claim is made. The candidate is screened, not adopted.
- Acceptance to promote this candidate to a reproducible diagnostic baseline: obtain the exact v1.0.3 archive in a network-enabled environment; record archive checksum and dependency/runtime versions; execute with input-preserving fragment mode and IPA output on the same explicitly scoped, rights-cleared sample; preserve raw input, normalized input and raw IPA; categorize segmentation, dialect, tone and transcription-convention differences. The module license does not grant rights to any input corpus.
- Issue #9 was updated with this screen and the exact DNS blocker. Issue #9 remains PARTIAL; this does not replace independent gold or expert adjudication.


## Lingua::LO::NLP CPAN mirror and checksum follow-up — 2026-11-17

- Located the exact `Lingua-LO-NLP-v1.0.3.tar.bz2` archive in multiple public CPAN mirror indexes (Kernel.org and Dogado); both list the 13 November 2017 release and 24,120-byte size.
- The Kernel.org mirror's CPAN `CHECKSUMS` manifest reports SHA-256 `dfaceced913af42a90b42e5eede390ac6aa183cac6f0ea7f7fa117bf3ceb79e7` for the 24,120-byte archive and `94c5c37323a67ebc554ce5b05a858f6259c66639cd76aabfc35694472bbc9ee4` for the uncompressed payload. The manifest contains a PGP signature, but it was not verified. These are published expected hashes only; the archive bytes were not acquired and the checksum was not independently verified.
- Metadata discrepancy retained explicitly: the CPAN v1.0.3 `.meta` declares license `perl_5`, while the separately pinned upstream GitHub tree currently recorded in `SRC-BETHKE-LINGUA-LO-NLP-2017` has an Artistic License 2.0 file. Without the exact archive bytes and its embedded license file, do not assume the CPAN release and pinned repository tree have identical licensing metadata or make a project-license compatibility determination.
- Acquisition attempts against the mirror still failed in this execution environment; the web retrieval layer rejects the bzip2 binary content type. No archive extraction, runtime execution, output, score, or accuracy claim is made. Local Perl 5.40.1 remains available, but the exact package and dependencies are not installed.
- Issue #9 was updated with the mirror locations, manifest hashes, dependency metadata and precise verification limits. The source registry and completion register now preserve this artifact-provenance evidence. Acceptance remains: acquire bytes in a network-enabled environment, verify SHA-256, inspect the archive's own license and dependency metadata, run input-preserving `get_fragments` plus experimental IPA on a rights-cleared common sample, and adjudicate mismatches with a qualified Lao specialist. No gold or accuracy score is created.


## Shared unresolved-target output checkpoint — 2026-11-22

- PR [#276](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/276) merged as `aaf62933200e90d3252909ef35e109735af1ea7e` from exact head `09be7af5f1ea4e5bf99b88589ad7ee920a8b3b3f`.
- The final Ukrainian target renderer now emits `???` for each contiguous unresolved run. It no longer emits a single `?` for a one-unit unknown or a variable-length run for multiple unknown units. The internal IPA diagnostic retains its separate unknown-unit representation and source positions.
- Python and browser adapters implement the same display rule. Regression coverage includes Python core/preview tests, browser engine tests and built Chromium UI tests.
- Exact-head verification: workflow [45002639491](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/45002639491) SUCCESS. Steps passed: independent IPA gold structure validation, evidence audit, Python tests, optional G2P harness syntax/CLI validation, browser engine tests, browser-data regeneration/reproducibility, Chromium UI tests and built-page asset checks.
- Post-merge Pages workflow [45002868618](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/45002868618) SUCCESS. The deployment is at https://clippyfirst.github.io/Lao-Ukrainian-Phonetic-System/.
- No Soft/Super-soft mode was added: the current Lao service has no distinct, reproducible evidence inclusion policy that would justify broader modes. Its phonetic/romanization route distinction remains separate from confidence/strictness.
- Open PR [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145) remains untouched; it changes the primary MekongPhon stage and is independent of this display contract.
- Research status remains beta; engineering verification does not establish expert-adjudicated pronunciation accuracy.


## Cross-service output contract matrix

The cross-repository comparison and exact verification/Pages evidence for Lao, Burmese, Khmer, Sinhala, Thai and Korean is maintained in [CROSS-SERVICE-OUTPUT-CONTRACT-2026-11-22.md](CROSS-SERVICE-OUTPUT-CONTRACT-2026-11-22.md). This is a status ledger, not a linguistic accuracy claim. Pending PRs are explicitly distinguished from mainline.


## Cross-service status refresh — 2026-11-22 09:05 UTC

- Canonical matrix refreshed and merged in PR [#279](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/279), merge SHA `b5b89fcd829c365c4083cf94bb5b6f7bbd3d03a5`.
- Four services have successful Pages deployments for their current shared-output runtime changes: Lao, Burmese, Khmer and Thai. Korean's deployed artifact passed HTTP smoke but its live browser smoke still exposed a stale test expectation; Korean PR #502 fixes both the live smoke script and its source-contract assertion, pending exact-head CI. Sinhala Pages cannot be created by the repository's current GitHub Actions token (`Resource not accessible by integration`); CI itself passes.
- Current acceptance gates are tracked in the matrix. No private-repository settings were changed, and no pronunciation rules or research data were fabricated to clear a deployment gate.


## Final six-service checkpoint — 2026-11-22 09:16 UTC

- Cross-service matrix PR [#281](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/281) merged as `f7f332036ec4aa7c12b7af91bda571092e2dde72`. It is the canonical current ledger for all six repositories.
- **Lao, Burmese, Khmer, Thai and Korean:** relevant shared-output runtime builds have successful GitHub Pages deployments. Korean's final PR [#502](https://github.com/ClippyFirst/Korean-Ukrainian-Phonetic-System/pull/502) fixed the last stale `???` smoke assertion; Pages run [45005791187](https://github.com/ClippyFirst/Korean-Ukrainian-Phonetic-System/actions/runs/45005791187) passed Python 3.11/3.12/3.13, browser tests/build, deploy, HTTP smoke and live Chromium smoke.
- **Sinhala:** PR [#27](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/pull/27) merged as `40693ab08248e63d00b1662793c85974c64548bf`. Python/API typed-null checks, compile checks and real Chromium browser output contract passed exact-head CI [45006349317](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45006349317) and main CI [45006462884](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45006462884). The browser test checks exact `/a/ → а`, unresolved `???`, mixed output and separate confirmed/diagnostic channels.
- **Sinhala Pages remains BLOCKED:** run [45006462823](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45006462823) fails in `configure-pages`; GitHub reports `Create Pages site failed: Resource not accessible by integration`. Repository owner must enable Pages manually or use an eligible plan. No repository settings or visibility were changed.
- **Sinhala optional romanizer:** strict `script-src 'self'` CSP blocks the vendored ITRANS WebAssembly module. The browser test verifies that the UI discloses the unavailable fallback while leaving the CSP unchanged. Adding `wasm-unsafe-eval` is a separate security decision, not silently included.
- Remaining research blockers: full same-fixture Python/browser parity across IPA, source spans, uncertainty and provenance; expert/adjudicated Sinhala and other language pronunciation evidence; open independent research PRs are listed in the matrix and remain untouched.
- Engineering CI success is not a linguistic accuracy claim. All six remain research/beta systems at differing maturity; Sinhala is still a partial prototype and is not hosted on Pages.


## Final cross-service parity checkpoint — 2026-11-22

- Sinhala PR #28 merged as `5f8ac3b6d970ae91f1d986d9cbea9692c0a1d6e7`. Shared fixture file `tests/fixtures/output-contract.json` now drives Python and real Chromium tests for /a i u/ exact matches, unsupported /æ/, unresolved consonants and mixed output. Exact-head CI [45007228412](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45007228412) and PR CI [45007232797](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45007232797) both SUCCESS.
- Sinhala still does not claim full phonological parity or linguistic accuracy. Pages remains blocked: latest deploy [45007319688](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45007319688) failed because `configure-pages` cannot create the site using the available integration token. Repository is private; owner action is required.
- Korean final UI/live-smoke checks and Pages passed at main SHA `fdc397417979d8c2458e8ffd11d065901ae3f93c`; handoff/test-register PR #500 was subsequently merged as `5e84cf75cdcc684af4d3f69a566620976e5ff6d6`. Duplicate PR #501 was closed as superseded by #502.
- Five public Pages deployments verified by successful main-branch deploy jobs; Sinhala is the single explicit deployment blocker.
- The canonical status ledger is [CROSS-SERVICE-OUTPUT-CONTRACT-2026-11-22.md](CROSS-SERVICE-OUTPUT-CONTRACT-2026-11-22.md).


## Sinhala API fixture extension — 2026-11-22

- PR #29 merged as `32c8e01bf735e5c3ca5ff56aa66048e115f3c5ce`; it runs the shared `tests/fixtures/output-contract.json` cases through both public API wrappers (`to_ipa`, `phoneticize_sinhala`) in addition to `analyze` and the Chromium browser test.
- Exact-head CI [45007497591](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45007497591) SUCCESS. Post-merge main CI [45007599602](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45007599602) is pending at the time of this note; merge commit is the final code state.
- Pages remains blocked by the private repository's Pages site-creation permission; latest failure is [45007599599](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45007599599).


## Final API/browser/Python gate closure — 2026-11-22

- Sinhala PR #29 post-merge CI [45007599602](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45007599602) completed SUCCESS. Shared fixtures now cover Python core, public API wrappers and Chromium browser rendering on the same expected input set.
- Sinhala Pages remains the only deployment blocker: [45007599599](https://github.com/ClippyFirst/Sinhala-Ukrainian-Phonetic-System-/actions/runs/45007599599) fails while creating the Pages site for the private repository; owner-level repository/plan authorization is required.
- The latest six-service matrix is `CROSS-SERVICE-OUTPUT-CONTRACT-2026-11-22.md`.


## Adversarial stress-test continuation — 2026-12-14

- Added `docs/audits/current/ADVERSARIAL-STRESS-TEST-DIAGNOSIS-2026-12-14.md` with code-path findings, exact unresolved areas, existing test coverage, PR reconciliation and acceptance criteria.
- No unsupported phonological rules were added. The observed unresolved markers are evidence-gated; see the diagnosis for the specific parser/phonology/adapter boundary and next acceptance requirement.
- No local tests were executed in this connector-only pass. Existing workflow results are distinguished from local execution; no new pass is claimed.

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


## Phonetic IPA coverage expansion — 2026-12-15

- New research audit: `docs/PHONOLOGY-AUDIT.md` (same branch) consolidates Vientiane segmental, tone-context and prosodic gaps. New evidence includes Ueda's single-speaker inventory and reported candidate allophones [Ued94], Yanagimura's acoustic analysis of all 25 ordered tone pairs [Yan11], and Enfield's foot/clitic structure [Enf07, Enf20].
- Current code comparison: `determine_tone()` is local to onset class, syllable type, vowel length and written tone mark; it does not yet encode adjacent-tone F0 coarticulation, phrase position or stress/foot context. Existing tests therefore verify lexical tone rules, not complete narrow IPA.
- Status: lexical inventory/rhyme conditioning PARTIAL; 25 contextual tone-pair realization TODO; stress/foot/clitic and allophone realization PARTIAL/TODO; independent Vientiane IPA gold BLOCKED (0 adjudicated records). No IPA targets were fabricated from corrupted source text or unmeasured tone trajectories.
- PR #145 remains open and non-mergeable; preserve its unique neural-first stage, but selectively port only after current-main integration tests and Pages inference architecture are resolved.
- Verification in this research pass: repository source and branch state inspected; main exact-head Verify run 49370716257 SUCCESS on `b69da2c24554a9922a9f0f9556de05ec57ccd000`. No local test commands were run. The new audit is documentation/research only and does not change runtime behaviour.

- Full-text Ueda extraction adds exact locators and testable profile constraints: short/long checked tone licensing; [24] isolated vs [22]/[23] connected variants in the weak first-rise category; /s/ front-vowel retraction, /h/ vowel nasalization, /y/ friction loss, /w/ variation, unreleased stop codas, light [33] syllables and question-particle [34] rise. OCR-damaged IPA symbols remain withheld. Yanagimura's PDF was not retrievable, so no numeric pairwise F0 curves are claimed.


## Final IPA coverage audit closeout — 2026-12-15

- Evidence-gated coverage audit merged by PR [#291](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/291) as main commit `c4f771fe20ffe14b863684ba68fa6b965810a11d`; starting main was `b69da2c24554a9922a9f0f9556de05ec57ccd000`.
- Exact PR-head Verify run [49409807241](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49409807241) SUCCESS; exact post-merge main Verify run [49410352204](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49410352204) SUCCESS. Both include independent IPA-gold schema, repository/data/evidence audit, Python tests, external-G2P syntax/CLI, browser engine tests, build, generated-data reproducibility, real Chromium UI and built-page/asset checks.
- PR [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145) remains open and non-mergeable. Fresh comparison after this merge: 24 commits ahead / 430 behind main; merge base remains `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`. Preserve its unique neural-first typed-IPA CLI stage; no wholesale merge. Acceptance remains selective port plus exact-head model, parity and Pages architecture verification.
- No local tests were run in this connector-only pass. No runtime code or IPA targets were changed. The current real blocker is source-located acoustic evidence and independent Vientiane IPA adjudication, not an engineering test failure.


## Numeric spellout → IPA extension (2026-12-15)

This section supersedes the earlier closeout sentence saying that no runtime code was changed; that sentence accurately described the prior research-only pass.

### Task ledger

- **PARTIAL — CLDR cardinal spellout:** locale-specific number spellout modules added for Lao (`lo`), Burmese (`my`) and Khmer (`km`), pinned to Unicode CLDR commit `dcd3a6bf709b98824148aac44e2417e3fc12ce94`. Native-script and ASCII digits, cardinal integers, locale-specific decimal tails (Lao/Khmer digit-by-digit; Burmese cardinal fractional tail), negatives, valid comma grouping and invalid grouping rejection are covered by new tests.
- **PARTIAL — IPA pipeline integration:** standalone and mixed-text numeric tokens now expand to source-language spoken orthography and enters the existing IPA-first engine. Original numeric input, spoken form, token status and source spans are retained in `numeric_expansion` metadata. This does not claim every resulting syllable has established IPA.
- **PARTIAL — context-sensitive numeric forms:** date/time/range/identifier-like tokens are withheld with an explicit context-required status rather than silently read as cardinals.
- **PARTIAL — mixed text:** standalone numeric tokens inside ordinary phrases expand when bounded by punctuation/whitespace. Attached forms such as `word123`, `ABC-123`, and ambiguous digit runs remain unresolved rather than guessed.
- **TODO — numeric modes:** date, time, year, currency, percentage, ordinal, phone/identifier digit-by-digit and mathematical-expression reading modes need explicit rules and tests.
- **PARTIAL — browser parity:** browser JavaScript mirrors the locale spellout and mixed-text expansion; browser tests are included. Python offsets count Unicode code points while JavaScript offsets count UTF-16 code units; a common offset contract remains TODO.
- **TODO — full grapheme coverage:** this numeric work does not complete the consonant/vowel/sign/conjunct × syllable-position × context matrix. All unsupported or ambiguous combinations still need explicit typed status and source-grounded IPA coverage.
- **DEFERRED — independent phonetic gold:** CLDR supplies orthographic number spellout, not acoustic IPA. Existing language-specific unresolved phonology remains unresolved; no gold IPA was fabricated.

### Implementation and verification trail

- Feature branch: `feat/cldr-numeric-spellout-ipa-2026-12-15`.
- PRs: Lao #293, Burmese #212, Khmer #596.
- TDD RED was confirmed before implementation: the new test modules failed collection because the numeric modules did not yet exist. After implementation, Lao's first run exposed a model-field placement error and Burmese's first run exposed a mistaken expected linker in the test; the model was corrected and the Burmese expectation was aligned to CLDR's 1001 rule.
- CLDR RBNF sources are pinned, not fetched dynamically at runtime. Official source paths: `common/rbnf/lo.xml`, `my.xml`, `km.xml` at the pinned revision.
- The implementation is not ready to merge until the exact latest PR heads pass all required CI, including browser smoke tests and the existing repository regression suites. Do not infer success from earlier commits or from tests merely existing.


## Owner scope decision and exact-head numeric continuation — 2026-12-15

- **User-directed scope:** independent IPA gold collection, audio submission, outside adjudication and independent-expert review are explicitly **DEFERRED / OUT OF SCOPE** for this continuation. They are not current execution blockers and no request for those materials is outstanding. Do not acquire, annotate or claim independent gold. Existing counts/accuracy statements remain historical factual disclosures only; no accuracy claim is introduced.
- **Work retained in scope:** continue using already registered, rights-checked public sources and existing code/tests to improve deterministic orthographic structure, source-phonology rules, typed IPA boundaries, Ukrainian IPA adaptation, numeric preprocessing, Python/browser parity, and fail-closed handling. Only add IPA values where existing source evidence gives an exact, applicable environment; unsupported combinations stay explicit.
- **Numeric continuation branch:** `feat/cldr-numeric-spellout-ipa-2026-12-15`, PR #293, exact head `76bc20ee50544488df9fbf86759d7e32aecf3448`. The latest exact-head workflows are all complete: Verify #4981 (run 49537992799) SUCCESS; MekongPhon benchmark #287 (run 49537992664) SUCCESS.
- **Verified fixes on this head:** protected numeric-leading hyphenated identifiers and spaced date/range separators from accidental cardinal expansion; Khmer structural segmentation benchmarks can disable pronunciation-number expansion so their source-reconstruction contract remains orthographic. Regression tests are included in the branch.
- **Numeric acceptance status:** cardinal spellout and the tested protected contexts are implemented; explicit date/time/year/currency/percentage/ordinal/phone reading modes remain TODO rather than being guessed. Python source spans are Unicode code-point offsets; browser source spans are UTF-16 code-unit offsets and carry an explicit unit label. This runtime-specific contract remains documented; no false parity claim is made.
- **Remaining phonological work:** existing profile-specific structural/context matrices remain PARTIAL/TODO and should be advanced from already available source-located evidence. Do not promote dictionary/model agreement, CLDR spellout, or parser coverage into pronunciation evidence. Preserve unresolved/provisional statuses and source provenance.
- **Local verification:** not run in this connector-only environment (the prior local clone attempt failed because github.com DNS was unavailable). Hosted exact-head CI above is the verification evidence; it does not replace unrun local commands or establish linguistic accuracy.


## Owner-directed one-pass continuation — 2026-12-15

- **Scope decision:** independent IPA-gold collection, audio acquisition/submission, outside annotator recruitment and independent adjudication are **DEFERRED / OUT OF SCOPE** for this continuation. Do not request these materials, acquire audio, or describe their absence as a current execution blocker. Existing zero-gold/accuracy disclosures remain factual; no accuracy claim is introduced.
- **In-scope work:** improve deterministic source orthography parsing, documented source-language phonology, typed IPA boundary, Ukrainian IPA adaptation, numeric preprocessing, mixed-script/punctuation handling, cross-runtime parity, regression coverage and evidence/documentation using already available, rights-checked sources. Never infer pronunciation from Unicode structure alone or promote orthographic coverage, dictionary/model agreement or number spellout into IPA evidence.
- **Task ledger at continuation start:** numeric cardinal spellout is implemented on the open PR branch #293 (exact head `9ae5f4284c3339c38bf7972d139be6ea98a299ee`); it is **PARTIAL pending merge and exact post-merge verification**, not mainline-complete. Exact-head hosted workflows: [49540236331](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49540236331) SUCCESS; [49540236302](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49540236302) SUCCESS. The PR changes numeric preprocessing only; it does not complete phonological coverage.
- **Language coverage ledger:** Lao: structural parser and Vientiane-oriented lexical tone/rhyme rules remain partial; adjacent-tone F0, phrase/foot prosody and contextual allophones remain TODO/evidence-limited. Existing provisional IPA and uncertainty boundary are preserved.
- **Verification boundary:** the current session uses the GitHub connector; no local shell/test command is claimed. Hosted run results are cited only for the exact PR heads above. Run the repository's full local commands when a checked-out runtime is available, and verify generated artifacts and exact post-merge main independently.
- **Method:** apply the Karpathy and Unlazy practices added to `AGENTS.md`; reuse this canonical handoff and the existing audit/completion registers. Do not create another plan, install Unlazy runtime machinery, or duplicate the numeric PR already in flight.


## Current-main numeric integration closeout — 2026-12-15

- **Current integration PR:** [#295](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/295) on branch `agent/integrate-lao-numeric-spellout-2026-12-15`, based on the latest `main`. The earlier numeric PR [#293](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/293) is stale/non-mergeable after the separate Karpathy/Unlazy guidance merge and is superseded by this clean current-main port. Preserve both branches; close the old PR only after the replacement passes exact-head checks.
- **Code head before this handoff sync:** `9c809d7018c783333e12b058963a122f62d78b78`. Exact-head checks: Verify [49579463743 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49579463743); MekongPhon benchmark [49579463689 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49579463689).
- **Verification qualification:** Both required exact-head workflows passed before this final handoff synchronization; fresh runs are required on the resulting handoff commit.
- **Implementation status:** CLDR RBNF numeric cardinal spellout is **PARTIAL pending merge and post-merge verification**. It handles supported locale/native and ASCII digits, integers, locale-specific decimal semantics, negatives and valid thousands grouping, then sends the spoken source-language orthography through the existing IPA-first engine. Dates, times, identifiers, currencies, percentages, ordinals, measurements, math expressions and unsupported digit scripts remain context-required/withheld, not guessed.
- **Evidence and licensing:** one consolidated source-registry record per locale references CLDR RBNF at pinned commit `dcd3a6bf709b98824148aac44e2417e3fc12ce94`. The registry records Unicode License v3 (SPDX Unicode-3.0) and the additional UTS #35/CLDR notice present in the pinned LICENSE. This is orthographic number data, not IPA evidence.
- **Owner scope:** independent IPA gold, audio acquisition and external adjudication remain **DEFERRED / OUT OF SCOPE**, not blockers. Existing phonological coverage gaps remain language-specific PARTIAL/TODO; no accuracy or full-IPA claim is introduced.
- **Local verification:** not run in this connector-only session. Hosted checks are the only test evidence claimed.


## Post-merge verification — CLDR numeric spellout and parser/CI fixes — 2026-12-15

- [PR #295](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/295) merged numeric spellout as `4e979ea17acf73e3a16d507ed7a8a1887aecf8db`. Exact PR-head Verify and MekongPhon benchmark passed; post-merge Verify [49581002404 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581002404), Pages [49581002399 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581002399), MekongPhon deterministic benchmark [49581002425 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581002425), and three-engine benchmark [49581002310 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581002310).
- [PR #296](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/296) fixed Python repeated-sign parsing: `--1` can no longer be accepted as `-1`. Merged as `172dd47d423ab609d673be018bf52af069a34d29`; exact PR-head Verify [49580737961 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49580737961) and MekongPhon benchmark [49580737919 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49580737919); post-merge Verify [49581002404 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581002404).
- [PR #297](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/297) fixed a benchmark-only GitHub API 403 rate-limit failure by using the workflow's read-only `github.token` for the pinned public corpus blob fetch. Merged as `cefcfc2e7cea8b6194efb9f392acb694987db6c4`; exact PR-head Verify [49581600069 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581600069), post-merge Verify [49581893248 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893248).
- **DONE_VERIFIED:** supported Lao cardinal number expansion, locale decimal/negative forms, place-value boundaries, Python/browser parity and malformed-sign rejection are in main. Numeric output is expanded as Lao orthography before the existing IPA-first analysis; it is not itself IPA evidence. Context-dependent dates, times, identifiers, currencies, percentages, ordinals and measurements remain withheld.
- **Benchmark status:** the pre-fix HVULao 1k stress run [49581002602 FAILED](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581002602) solely because the anonymous GitHub API request received HTTP 403 rate limit before dataset load/model inference. The token fix is merged; exact-main HVULao 1k rerun [49581893184 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893184), aggregate artifact [16902410909](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893184/artifacts/16902410909), SHA-256 `fd7e8854bdc32f998e9f22e1eb39e1b5c6f32b6c3bd79473f84abc074c4cdd09`. Hybrid v2 rerun [49581893348 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893348), artifact [16902301053](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49581893348/artifacts/16902301053), JSON SHA-256 `449f87bf60b63f3e5b41b83c050045862b656aab95e1cbb2c556aa6397146554`. It confirms 1,000/1,000 Ukrainian renderings, 661/1,000 complete segmental IPA sentences, 228/1,000 parseable tonal IPA rows, only 10 fully order-aligned and 4 partially aligned tone rows, and zero unexpected runtime errors. This remains an engineering stress test, not phonetic accuracy. The HVULao run confirms engineering coverage only: hybrid rendering 1,000/1,000, complete IPA sentences 661/1,000, neural 934/1,000, 0 unexpected runtime errors; no IPA accuracy is measurable.
- Independent Vientiane IPA gold, audio acquisition and external adjudication remain **DEFERRED / OUT OF SCOPE**. The 25 adjacent-tone contexts and remaining profile-conditioned prosody/allophones remain PARTIAL/TODO as recorded above; no accuracy claim is introduced.
- Local shell commands were not run in this connector-only session; only the cited hosted checks are claimed.


## Neural CLI stage boundary — 2026-12-15

- Ported the non-divergent stage-separation portion of the open historical PR #145 onto a fresh branch based on current main. PR #145 itself remains untouched because its head is 436 commits behind and diverged.
- The deterministic rules CLI default is preserved. When the user explicitly selects a MekongPhon tonal or non-tonal engine, CLI now calls stage 1 `transcribe_ipa()` by default; stage 2 IPA → Ukrainian is explicit via `--to-ukrainian`.
- Added CLI regression tests for stage-1 default, explicit stage 2, non-tonal selection, unchanged deterministic default, no silent fallback on missing neural dependencies, and rejection of the target flag on unrelated engines.
- This does not alter browser Pages or change the neural model's optional dependency contract. Exact-head CI is pending; classify PARTIAL until verified.


## Neural CLI IPA-first stage — exact-head and post-merge verification — 2026-12-15

- PR [#299](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/299) merged as `a687a9c64243f73f74a7a7fe9b5503dc2ebb402b`.
- The historical open PR #145 remains untouched; its head is 436 commits behind and diverged. PR #299 ported only the small CLI stage-separation behavior onto current main while preserving deterministic rules as the default.
- Exact PR-head Verify [49592854398 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49592854398) and deterministic rule-profile benchmark [49592854307 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49592854307). Exact post-merge main Verify [49593248244 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593248244) and deterministic rule-profile benchmark [49593247960 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593247960).
- **DONE_VERIFIED:** deterministic rules remain default; explicitly selected MekongPhon engines return stage-1 typed IPA only unless `--to-ukrainian` is supplied. The flag is rejected for unrelated engines. Missing optional neural dependencies do not fall back to rules.
- Mainline HVULao 1k, Hybrid v2 HVULao 1k and three-engine benchmarks on merge commit `a687a9c` were still running when this note was written. Prior exact-main runs on `cefcfc2` passed, but the new post-merge benchmark executions are not yet claimed as passed.
- Static Pages remains a deterministic browser engine; this CLI change does not add a deployed neural inference backend or alter web runtime.


## PR #299 post-merge benchmark closeout — 2026-12-15

The remaining benchmark workflows on exact merge commit `a687a9c64243f73f74a7a7fe9b5503dc2ebb402b` have now completed successfully:

- Main Verify [49593248244 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593248244).
- MekongPhon deterministic rule-profile benchmark [49593247960 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593247960).
- HVULao 1k three-engine stress benchmark [49593248197 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593248197), artifact [16906565720](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593248197/artifacts/16906565720).
- Hybrid v2 HVULao 1k benchmark [49593248152 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593248152), artifact [16905484688](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593248152/artifacts/16905484688).
- MekongPhon three-engine benchmark [49593248146 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593248146), artifact [16906665081](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49593248146/artifacts/16906665081).

**DONE_VERIFIED:** PR #299's CLI stage separation passes exact PR-head and post-merge Verify, and all configured post-merge deterministic/neural benchmark workflows pass. These engineering and cross-engine comparison runs do not create independent IPA gold or empirical accuracy claims.


## Current owner-scope and PR #145 reconciliation — 2026-12-15

- Current main before this handoff update: `14cb307cfed48eeff3cd4a5bcff8fe2a08b989a0`. Exact-main Verify [49596005789 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49596005789).
- Fresh compare: PR [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145), branch `feat/mekongphon-first-stage`, head `a70769d7005e40e15b68a3df181cadbfa4cce51f`, is 24 commits ahead / 439 behind current main; merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`. The typed IPA stage-1 API and explicit CLI stage separation have since been selectively integrated through PR #299; current CLI keeps deterministic rules as default. PR #145's remaining material delta is neural-first CLI default. Keep it open and do not merge/rebase wholesale pending an explicit architecture decision.
- **Owner scope for this execution:** independent IPA-gold acquisition, external annotator/adjudicator recruitment, and audio-based accuracy adjudication are **DEFERRED / OUT OF SCOPE**, not blockers to the current engineering work. Existing issues #9 and #99 remain preserved as research backlog; they are not acceptance gates for this pass. No gold corpus or empirical accuracy is claimed.
- Current engineering ledger: DONE_VERIFIED — typed IPA boundary, deterministic/explicit neural stage separation, Unicode/orthographic parsing gates, and configured exact-main Verify; PARTIAL — modern Lao orthographic grammar, lexical/rime conditioning, contextual tone-pair realization and connected-speech rules; DEFERRED — independent IPA gold/audio adjudication and neural-first CLI default decision.
- Readiness remains an engineering-verified research prototype, not linguistically release-ready. Tone/contextual realization is not fabricated where the current source registry does not support a deterministic mapping.


## Current-main closeout — 2026-12-15 (follow-up)

- Current main: `8919e045b3cfd67ac8d7dda2435c8c37a4fd4340` (PR #302 merged). Exact post-merge Verify [49617716087 SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49617716087).
- The canonical tone resolver and registry already encode the five Ueda (1994) central-Vientiane tone categories and source-reported live/checked × vowel-length distinctions. Keep the profile scoped to the source's single Haysok informant; do not universalize it or conflate it with Erickson's separate six-tone framework.
- PR #145 remains open by design: 24 commits ahead / 440 behind, diverged; its only remaining material proposal is neural-first CLI default, which conflicts with the adopted deterministic-default contract. PR #299 already ported the stage-separation behavior. No wholesale rebase/merge.
- **DONE_VERIFIED:** PR #302 owner-scope reconciliation and current-main Verify.
- **PARTIAL:** source-supported five-tone category/rhyme resolver exists; lexical coverage, connected-speech surface variation, multi-syllable prosody, some coda/onset analyses and Ukrainian labialization policy remain incomplete or evidence-limited.
- **DEFERRED / OUT OF SCOPE:** independent IPA gold/audio adjudication and neural-first CLI default architecture decision. These are not gates for the current engineering pass.
- Readiness: engineering-verified partial research prototype; not linguistically release-ready. No empirical accuracy claim.


## PR #145 divergence refresh — 2026-12-15

- Current main at refresh: `84d607f1d6d9453eb26c671233759ca5140ca985` (after PR #304 completion-register reconciliation).
- Fresh compare of `feat/mekongphon-first-stage` against current `main`: 24 commits ahead / 442 behind; diverged from merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`.
- Keep PR #145 open and untouched. Its neural-first CLI default remains inconsistent with the adopted deterministic-default contract; the required explicit stage separation has already been ported via PR #299. No need to merge the stale branch wholesale.
- Owner scope unchanged: independent IPA-gold/audio adjudication is DEFERRED / OUT OF SCOPE, not an engineering blocker. Lao tone/rhyme coverage is source-backed at the Vientiane inventory/rule level but full lexical/contextual phonology remains PARTIAL.


## Final current-main closeout — 2026-12-15

- Current main: `f9d18ae199bc93ea68e70df2b17b8b05e2d10859` (PR #305 merged; PR #304 completion-register update also merged). Exact post-merge main Verify check: SUCCESS.
- Fresh PR [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145) comparison: 24 commits ahead / 443 behind, diverged from merge base `c0d7218da907dbe0bae6cadb42824ca0cd09b83a`. Keep open and untouched; deterministic CLI default remains the adopted contract, and PR #299 already ported explicit stage separation.
- `LAO-PHON-001` remains PARTIAL: the source-scoped Vientiane five-tone and plain/checked-rhyme × length resolver are implemented and tested, but complete lexical/contextual coverage and connected-speech realization are not.
- Independent IPA gold/audio adjudication and the neural-first CLI default decision remain DEFERRED / OUT OF SCOPE; no accuracy or universal-converter claim.
- Readiness: engineering-verified partial research prototype, not linguistically release-ready.

## Continuation — evidence-gated tone/rhyme and connected-speech work (2026-12-16)

- Starting main: f558de65b6ec1b24bff5b5ab3d6a3494b27bd741; branch: research/phonology-coverage-2026-12-16.
- Implemented Ueda (1994, pp. 96, 104–110) open-rhyme restriction: a short open monophthong is no longer mislabeled as a dead/checked syllable and cannot select a dead-short tone row. Long open vowels and source-recognized diphthongs remain live; short checked rhymes remain dead.
- Added connected_speech_tone_variants: only for explicitly supplied non-final connected context and lexical low-rising tone, it exposes Ueda's reported [24]/[23]/[22] surface alternatives. This is not a deterministic selector or a sixth lexical tone.
- Added regressions for open short, open long, short checked, and connected low-rising alternatives. Exact PR-head CI: Verify run 49736618927 SUCCESS (Python test job) and MekongPhon deterministic profile benchmark run 49736618828 SUCCESS on b8e9deefbd9d293e5da35f2255be2983cc40ae81. The subsequent documentation sync is verification-only.
- Still PARTIAL: no complete lexical tone × rhyme table, measured contour model, automatic connected-speech context selector, disputed onset/coda resolution, or Ukrainian policy for unit labialized consonants. Ueda's Vientiane five-tone analysis and Erickson's separate six-tone/labialized-unit analysis remain distinct.
- No audio/IPA gold was fabricated. Readiness remains an engineering-verified partial research prototype.

## Post-merge verification — 2026-12-16

- PR #307 merged as 5118d8cd7b18861898b619a53e5d5ccd9563c88c. PR-head Verify 49736618927 and deterministic profile benchmark 49736618828 passed on the pre-closeout head; final PR-head Verify 49736802544 and deterministic profile benchmark 49736802638 also passed after the verification-note sync.
- Exact merged-main Verify 49737021733 SUCCESS; MekongPhon deterministic rule-profile benchmark 49737021640 SUCCESS; MekongPhon three-engine benchmark 49737021670 SUCCESS; HVULao 1k three-engine stress benchmark 49737021731 SUCCESS; Hybrid v2 HVULao 1k stress benchmark 49737021715 SUCCESS.
- Exact-head test evidence: 397 Python tests and 30 Chromium UI tests passed. All listed merged-main verification and benchmark jobs completed SUCCESS.
- Final implementation merge SHA: 5118d8cd7b18861898b619a53e5d5ccd9563c88c. The only remaining open PR is #145, which remains divergent and proposes a neural-first CLI default that conflicts with the deterministic-default contract; it was intentionally left untouched.


## Test-discovery closeout — 2026-12-16 (PR #309)

- Starting main: `1980229a595765489adb9f545fa710500139d611`.
- PR [#309](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/309) merged by squash as `62cc7b69d5084bc010241adb4d7bb0cd8a91f9a7`.
- Corrected `tests/test_mekongphon_cli.py`: the existing `--to-ukrainian` rejection test had been indented beneath the `if __name__ == "__main__": unittest.main()` guard, after the runner invocation, so pytest did not collect it. The test now belongs to `MekongPhonCliTests` and covers rejection for `rules`, `hybrid-v2` and `meta-hybrid-v3`.
- Exact PR-head Verify [49748592300 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49748592300) on `157d830c728e902ac446e8c2ee27e512a4e018b4`; Python tests, repository/evidence audit, external-G2P CLI validation, browser-engine tests, build, generated-data reproducibility, Chromium UI and built-page/asset checks all passed.
- Runtime behavior and architecture unchanged: deterministic `rules` remains the default; MekongPhon stage-one IPA remains explicit; no neural-first CLI default or browser inference contract change.


## Unknown-coda tone withholding — 2026-12-16

- Starting main: `719cec16ad43140561bd88e2bf41eb9d9f99bcc9`; implementation PR [#312](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/312) merged as `aff67c65a2d4604e2fdfd55e0cb3ef532d41106d`.
- `classify_syllable_type` now returns unresolved when a written coda is absent from the consonant registry, has no IPA final, or has a final outside the explicitly modeled stop/glottal and sonorant sets. It no longer falls through and treats such an input as an open rhyme.
- Regression test covers an unknown coda and a registry coda whose final is unclassified; both must yield no tone and `TONE-NOT-ESTABLISHED-FOR-COMBINATION`.
- Exact PR-head Verify run [49805446551 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49805446551); deterministic rule-profile benchmark [49805446644 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49805446644). No phonological rule or IPA value was added.
- This closes the implementation fail-open defect only. Full lexical tone × rhyme coverage, contextual contour prediction and Ukrainian labialization policy remain PARTIAL / evidence-limited. Independent IPA gold/audio adjudication remains DEFERRED / OUT OF SCOPE.


## Wildcard-tone fallback guard — 2026-12-16

- PR [#314](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/314) merged as `aa508199c78d54621be64b1be26e619eac35b567`.
- `determine_tone` now stops before wildcard lookup whenever rhyme classification is unresolved. A wildcard row may generalize only across an already classified live/dead rhyme; it cannot turn an unknown coda or short open monophthong into a tone-bearing known environment.
- Regression test injects a synthetic class-wide wildcard rule and verifies both unresolved cases remain withheld. Exact PR-head Verify [49806208359 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49806208359); deterministic rule-profile benchmark [49806208556 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49806208556).
- Together with PR #312, this closes the unknown-coda fail-open path and the wildcard fallback path. It does not add tone inventory, lexical coverage or IPA labels. LAO-PHON-001 remains PARTIAL.


## Continuation — Lao tone × rhyme and labialization target policy (2026-12-16)

- Starting main: `07e2d3146e82a8f0f9eb0e745032e9463fb5a968`; branch: `research/record-lao-tone-rhyme-and-labialization-policy-2026-12-16`.
- Added `data/lao/tone_rhyme_evidence.json`: Ueda's five-tone plain/checked rhyme distributions, Erickson's separate six-tone rhyme-count analysis, and source-scoped short-vowel/glide-coda restrictions. Added schema and tests; no source analyses were merged.
- Added `data/lao/ukrainian_labialization_policy.json`: independent IPA /w/ remains under the existing «в» segment mapping; unit /Cʷ/ is not expanded as «Cв»; /Cw/ is adapted only when a two-segment sequence is established; unresolved written C+ວ remains withheld. Added schema and tests.
- This is a bounded evidence/abstention implementation, not the complete lexical tone × rhyme matrix or a final specialist-approved Ukrainian spelling system. No runtime phonology, IPA gold or generated artifact changed.
- Local tests were not run in this connector-only environment; exact-head hosted CI is required.
- Remaining: source-located lexical probes for each tone × vowel × length × coda cell; dialect/lexeme reconciliation of labialized onsets; qualified Ukrainian target review.

## Structured contextual Vientiane tone evidence — Yanagimura (2011) — 2026-12-16

- The existing research note described the 5 × 5 contextual-tone experiment; this change makes its source scope and aggregate results inspectable in `data/lao/connected_speech_tone_evidence.json`, with schema `schemas/lao-connected-speech-tone-evidence.schema.json` and regression tests.
- The source records all 25 ordered tone pairs in nonce /maalaa/ sequences; four Vientiane-born speakers; 600 utterances collected, 568 analyzed after excluding 32 incorrect/creaky productions.
- Carryover is assimilatory and larger than anticipation. Pooled carryover F0 differences across the second syllable are 51 Hz at syllable onset, 29 Hz at vowel onset, 11 Hz at vowel midpoint and 4 Hz at vowel offset; preceding-tone effects are significant at all seven measured positions. Anticipatory differences are no more than 4 Hz in the first syllable in this design.
- Pair rows record coverage only. Per-pair numerical contours, speaker tracks and token estimates are explicitly not reproduced. Tone labels T1–T5 remain in Yanagimura's source convention and are not equated automatically with Ueda's five tone categories.
- This improves contextual evidence bookkeeping only. No connected-speech surface contour selector, lexical tone reclassification, IPA gold or Ukrainian mapping is added. The 25 nonce pairs all use long open /aa/; they do not fill lexical tone × vowel × length × coda cells.
- Local tests are unavailable in this connector-only environment; exact-head hosted CI is required. Remaining work: lexical/rime probes, licensed token-level audio/F0 tracks, prosodic annotations, held-out validation, and specialist reconciliation of dialect-specific labialization.

## Merge verification — Yanagimura contextual tone evidence — 2026-12-16

- PR [#317](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/317) merged by squash as `4312ba55eb113dbd6fc14f8947aea13de9b9d9a2`.
- Exact PR-head Verify [49821116595 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49821116595). This validates the new JSON/schema/tests and repository verification; it does not validate a surface-contour predictor.
- `LAO-CONNECTED-TONE-EVIDENCE-001`: DONE_VERIFIED for the bounded 25-pair source register. `LAO-PHON-001` remains PARTIAL: lexical tone × vowel × length × coda cells and contextual surface prediction are incomplete.
- Current runtime remains unchanged. Local tests were not run in this connector-only environment. Open PR #145 remains intentionally untouched because its neural-first CLI default conflicts with the adopted deterministic-default contract and it is divergent.

## Cole (2016) lexical tone/rhyme probes — 2026-12-16

- Added `data/lao/lexical_tone_rhyme_probes.json`, its schema and tests. Four lexical probe pairs preserve Cole's own field-note forms: two vowel-quantity contrasts (`can`/`caːn`, `pʰɛ̄`/`pʰɛ̄ː`) and two tone contrasts (`pâː`/`pāː`, `kʰōp`/`kʰop`). The paper's note says unlabelled examples are Cole's field notes; items explicitly marked VO are from Osatananda (1997).
- The register separately captures Cole's secondary report of Osatananda's tone availability by rhyme shape: CVV and CVSon allow five tones; CVVObs two contour tones; CVObs high/mid; CV only mid and non-final. This is explicitly secondary reporting, not direct inspection of Osatananda's dissertation text.
- Source forms are retained verbatim. Project IPA and Ukrainian adaptation remain null; no runtime tone assignment is introduced. This is a small lexical probe set, not a full tone × vowel × length × coda matrix.
- Local tests were not run in this connector-only environment; exact-head hosted CI is required.

## Cole (2016) lexical tone/rhyme probes — merge verification — 2026-12-16

- PR [#318](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/318) merged by squash as `7ed2980e386e9e7d9d2dc4f9eccca36764c661c6`.
- Exact PR-head Verify [49823532871 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49823532871). The schema and regression suite passed; no runtime phonology or generated artifact changed.
- This verifies four source-reported lexical probes and five secondary rhyme-shape distribution reports only. Direct Osatananda dissertation inspection and a balanced lexical tone × vowel × quantity × coda sample remain outstanding.


## Ueda (1994) lexical tone × rhyme probes — 2026-12-16

- Starting main: `96e7e7b0e7bc50c60f027c5fc0d7b16728cc56bb`; branch: `research/ueda-1994-lexical-tone-rhyme-probes-2026-12-16`.
- Inspected the J-STAGE PDF page images for printed pp.107–108 and extracted nine lexical examples: five plain-rhyme examples instantiate all five basic tone labels; two long-checked examples instantiate falling tones; two short-checked examples instantiate high-rising and high-mid.
- Added `data/lao/ueda-1994-lexical-tone-rhyme-probes.json`, strict JSON Schema and tests. The register preserves source romanization, tone labels, rhyme shape, quantity, coda, numeric contour and exact page locator. Project IPA and Ukrainian adaptation remain null.
- This is a bounded lexical evidence addition, not a complete tone × vowel × length × coda matrix or a surface-contour model. No runtime rule changed. Exact-head Verify is required before merge; local tests are unavailable in this connector-only session.


## Erickson Lao source bibliography correction — 2026-12-16

- Corrected the earlier erroneous 1996 date to **2001** and reclassified the item as a conference-proceedings chapter, pp. 135–148, in Adams & Hudak (eds.), *Papers from the Sixth Annual Meeting of the Southeast Asian Linguistic Society*.
- Updated the canonical source ID to `SRC-ERICKSON-LAO-2001`, switched to the verified SEALang `pdf4` record, and updated dependent policy/matrix/schema/tests.
- Bibliographic verification: SEALang proceedings record and Glottolog reference 100856. This is metadata correction only; it does not settle Ueda/Erickson phonological scope or enable a Ukrainian /Cʷ/ mapping.


## 2026-12-16 — Ueda lexical probes and Erickson bibliography merge verification

- PR [#320](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/320) merged as `01021a6ba5126037677966662ab2b7a5994175ee`; exact-head Verify [49835565206 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49835565206). Nine Ueda (1994) source-located lexical examples now cover all five basic tone labels plus long- and short-checked examples. Project IPA and Ukrainian adaptation remain null.
- PR [#321](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/321) merged as `98ae6a268ab07f2c8451f08bec11533560b4af48`; exact-head Verify [49836676661 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836676661). Post-merge Pages deployment [49836940961 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836940961) and pinned MekongPhon three-engine benchmark [49836941019 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836941019).
- The erroneous Erickson 1996 bibliography is corrected to the 2001 SEALS proceedings chapter and source ID `SRC-ERICKSON-LAO-2001`; the test suite asserts year, publication type, page range and canonical URL. The five-tone Ueda and six-tone Erickson source analyses remain separate; unit /Cʷ/ Ukrainian adaptation remains unadjudicated.
- Full lexical tone × vowel × length × coda coverage and contextual surface-contour prediction remain PARTIAL. The nine Ueda examples are one-informant lexical probes, not a balanced corpus or project IPA gold.
- Post-merge main Verify run [49836941535](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836941535) was still running at the time this entry was written; the final result must be read from that run before closeout.


## Final-main verification closeout — 2026-12-16

- Final implementation main at this checkpoint: `1a45ab7011f13f72fc476f68ca0e288c8d1064b0` (Ueda lexical probes, Erickson 2001 bibliography correction and merge-verification handoff).
- Exact final-main Verify [49838298080 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49838298080): independent IPA corpus structural check, repository evidence/data audit, Python tests, external-G2P harness syntax/CLI, Node/browser engine tests, generated browser data reproducibility, Chromium UI tests and built-page/relative-asset checks.
- PR-head Verify for Ueda probes [49835565206 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49835565206); PR-head Verify for Erickson bibliographic correction [49836676661 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836676661); documentation closeout PR [49838050613 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49838050613).
- Post-merge Pages deployment [49836940961 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836940961) and pinned MekongPhon three-engine benchmark [49836941019 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49836941019).
- This supersedes the earlier pending status for main Verify run 49836941535. The final-main run 49838298080 passed. No remaining CI blocker for these evidence/documentation changes.


## Exact-current-main reconciliation — 2026-12-16 (continuation)

- Re-read the default-branch tree: current `main` is `7d51fc10a7f3c6b15f998fcafdcacde4268a9bd5`. Exact-main push workflow `verify` run [49838931169 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49838931169).
- Open PR inventory: PR [#145](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/145) remains open and non-mergeable. It proposes changing the deterministic CLI/Python default to neural-first and is materially divergent; leave it untouched pending an explicit architecture decision. The typed stage-one IPA API previously selected from that work remains preserved on main.
- Evidence state: Yanagimura's 25 ordered tone-pair contextual register, Cole's four lexical probes, Ueda's nine lexical examples and Erickson (2001) bibliographic correction are integrated. They remain bounded source evidence, not a complete lexical tone × vowel × quantity × coda matrix or a surface-contour predictor. Project IPA and Ukrainian outputs remain withheld for these evidence rows.
- Remaining acceptance: balanced, rights-cleared lexical coverage by rhyme/quantity/coda; source-specific dialect reconciliation; validated connected-speech contour prediction; specialist-adjudicated Ukrainian labialized-onset policy; independent IPA/audio gold; and exact orthographic source-role derivation. Local tests were not run in this connector-only environment; the hosted main workflow is the available verification evidence.
- Readiness: engineering-verified partial research prototype, not a linguistically validated/release-ready transcription system.


## Vientiane Lao additional-source search closeout — 2026-12-16

- A focused search of Ueda (1994), Yanagimura (2011/2013), Osatananda (1997), Enfield's Lao conversation corpus and recent Lao speech resources found no additional source-located, rights-cleared Vientiane lexical/audio corpus that fills the remaining acceptance criteria.
- Ueda's live/checked distribution is already represented in `tone_rhyme_evidence.json`: live rhymes permit all five tones; long checked rhymes two falling tones; short checked rhymes high-rising and high-mid. This is one Haysok informant's source analysis, not a complete lexical inventory.
- Enfield (2015) provides conversational repair/particle context but not confirmed Vientiane provenance or tone-aligned phonetic measures. MekongPhon (2026) has 367k Lao orthography–IPA pairs but dialect subset, speaker/style metadata, tone/length convention, audio and exact data license remain unverified from the available paper description. No new lexical IPA values were imported.
- **Status unchanged:** lexical tone × vowel × quantity × coda PARTIAL; contextual surface contour predictor PARTIAL; Vientiane conversation/focus/particle phonetics PARTIAL; Ukrainian /Cʷ/ adaptation specialist review required; independent IPA gold DEFERRED. PR #145 remains untouched.


## Current-main and Vientiane evidence-search closeout — 2026-12-16

- Documentation PR [#324](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/324) merged; current `main` is `decac5ec31ae978d012548311437ed4a3eb7b00a`; hosted Verify [49904015654 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49904015654).
- A focused search of Ueda (1994), Yanagimura (2011/2013), Osatananda (1997), Enfield's Lao conversation corpus and recent Lao speech resources found no additional source-located, rights-cleared Vientiane lexical/audio corpus that fills the remaining acceptance criteria.
- Ueda's live/checked distribution is already represented in `tone_rhyme_evidence.json`: live rhymes permit all five tones; long checked rhymes two falling tones; short checked rhymes high-rising and high-mid. This is one Haysok informant's source analysis, not a complete lexical inventory.
- Enfield (2015) provides conversational repair/particle context but not confirmed Vientiane provenance or tone-aligned phonetic measures. MekongPhon (2026) has 367k Lao orthography–IPA pairs but dialect subset, speaker/style metadata, tone/length convention, audio and exact data license remain unverified from the available paper description. No new lexical IPA values were imported.
- **Status unchanged:** lexical tone × vowel × quantity × coda PARTIAL; contextual surface contour predictor PARTIAL; Vientiane conversation/focus/particle phonetics PARTIAL; Ukrainian /Cʷ/ adaptation specialist review required; independent IPA gold DEFERRED. PR #145 remains untouched.


## LDC Babel Lao corpus candidate reconciled — 2026-12-17

- Re-inspected the already-registered source `SRC-LDC-BABEL-LAO-2017` against the official LDC catalogue, the 17-page Lao Language Specific Peculiarities document, and the exact non-member user agreement. This is a refinement of an existing source record, not a duplicate corpus registration.
- The LDC catalogue reports approximately 207 hours of 2013 conversational and scripted telephone speech for the Vientiane dialect region, native-speaker recording design, ages 16–60, approximately equal gender distribution, UTF-8 transcripts, 8 kHz/8-bit A-law SPHERE and 48 kHz/24-bit PCM WAV.
- The companion LSP says its database's word-level phonemic transcriptions use X-SAMPA (pp. 7–8), its source-specific database analysis adopts six tones (pp. 12–15), and word segmentation uses POS/dictionary guidance. Keep this six-tone analysis distinct from Ueda's five-tone description; do not treat it as measured F0 or project IPA gold. The public sample does not expose token-level F0 measurements. The exact full-package speaker metadata, phonemic annotation files, and audio/transcript alignment remain uninspected.
- Added the exact LDC non-member agreement as a separate rights source. The agreement PDF itself is undated (the 2017 date belongs to the corpus citation, not the agreement); it permits only non-commercial linguistic education/research/technology development, allows limited excerpts in reports, requires a signed agreement, and prohibits further publication, retransmission, disclosure, copying, reproduction or redistribution. No audio/transcripts or bulk derivatives may be committed to this public repository under that agreement. For-profit and not-for-profit member terms were not reviewed.
- Updated the existing source row, added two source-scoped claims and regression coverage. No new runtime rule, lexical IPA, Ukrainian output, F0 value, gold label, or corpus artifact was added.
- **Status:** source metadata and rights terms are DONE_VERIFIED; actual data access and analysis remain BLOCKED pending a suitable signed agreement and delivery. Acceptance requires package-manifest inspection, speaker/dialect and transcript/audio linkage audit, a bounded Vientiane lexical pilot with measured F0/duration/voice-quality values, and specialist review of the source-specific six-tone versus five-tone analysis.


## Verification closeout for LDC2017S08 source reconciliation — 2026-12-17

- Evidence/test commit: `17be501f99bf368ff23a9b1f4d39e40e9aa8ac53`; exact hosted Verify run [49925067625 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49925067625), including source-registry audit, Python tests, generated-data checks, browser-engine tests and Chromium UI tests.
- Evidence/test commit `17be501f99bf368ff23a9b1f4d39e40e9aa8ac53` passed the exact hosted Verify run. Subsequent commits only synchronized provenance and verification documentation; no runtime, schema, evidence values or tests changed after the passing evidence/test commit. See PR #325 for the current documentation head.
- Local verification attempt: `git clone --depth 1 --branch docs/lao-source-search-handoff-reconcile-2026-12-16 https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System.git /tmp/lao-repo && cd /tmp/lao-repo && python -m pytest -q tests/test_source_registry.py` — BLOCKED before checkout because this environment could not resolve `github.com`; no local test pass is claimed.
- PR [#325](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/pull/325) remains open and unmerged. PR #145 remains untouched and divergent.


## Ueda (1994) live/checked rhyme-tone licensing — 2026-12-17

- Expanded the existing SRC-UEDA source scope with full-text locators for the short/long vowel inventory, nine codas, live/checked rhyme definitions and tone licensing.
- Added claim CLM-LAO-UEDA-LIVE-CHECKED-TONE-LICENSING to preserve the distinction: all five tones on live rhymes; [34]/[33] on short checked; [21]/[52] on long checked.
- Contour numbers are the author's approximate pitch-level notation, not Hz or measured F0. Examples are phonemic lexical forms; the article supplies no audio, instrumented duration/formant/F0 dataset or multi-speaker statistics.
- Keep this one-informant Vientiane evidence separate from LSP's six-tone database analysis. No runtime or Ukrainian mapping changed.


## Ueda (1994) tone-rhyme evidence verification closeout — 2026-12-17

- Evidence/test head: 5f724c8dfe2129929bd52c5a9093e2f6897370df.
- Exact Verify [49997026161 — SUCCESS](https://github.com/ClippyFirst/Lao-Ukrainian-Phonetic-System/actions/runs/49997026161): 400 Python tests, 211 Node/browser-engine tests, 30 Chromium UI tests, evidence/data audits, generated-data reproducibility and built-page/relative-asset checks.
- This verifies the expanded SRC-UEDA source scope, linked claim and regression test. It does not provide multi-speaker lexical acoustic measurements or complete tone × vowel × quantity × coda coverage.
- PR #325 remains open and unmerged; PR #145 remains untouched. No deployment was performed.
