# Numeric input → Lao words → IPA

**Status:** PARTIAL implementation; engineering tests are running on the feature branch.

## Supported behavior

`lao_ukrainian.spellout_cardinal()` expands unambiguous standalone cardinal tokens, including tokens embedded in mixed text when separated from letters by punctuation or whitespace written with Lao digits U+0ED0–U+0ED9 or ASCII digits. It supports integers, decimal fractions (fractional digits read individually), negative values, and correctly grouped thousands. `lao_ukrainian.analyze()` routes numeric-only and mixed-text numeric tokens through this expansion and then through the ordinary Lao structural analysis → phonology → typed IPA → Ukrainian adapter. The returned `Analysis.numeric_expansion` preserves original tokens, source spans, spoken Lao forms, ruleset and pinned source revision. The browser runtime uses the same rules; its source offsets are marked as UTF-16 code units.

## Evidence and data provenance

The number-spelling rules are taken from Unicode CLDR Rule-Based Number Formatting, locale `lo`, `common/rbnf/lo.xml`, pinned at commit `dcd3a6bf709b98824148aac44e2417e3fc12ce94`. Source: [CLDR RBNF file](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/common/rbnf/lo.xml). CLDR specifies spellout forms including 0–9, 10, 20, tens, hundreds, thousands, ten-thousands, hundred-thousands and millions. The repository does not invent these forms.

## Deliberate non-guesses

The mixed-text tokenizer also withholds dates, times, ranges and separator-based phone-like strings; currency symbols and a bounded set of currency codes; percentages; URLs, email addresses, social handles and hashtags; English ordinal suffixes; common measurement-unit suffixes; mathematical expressions; malformed thousands grouping; and digit scripts not supported by the locale. These are marked as context-required or invalid rather than assigned a guessed pronunciation. Punctuation and symbols remain structural/non-linguistic unless a dedicated reading mode is selected.

Date/time/range/identifier-like forms (for example `2026-12-15`) are marked `CONTEXT_REQUIRED` rather than read as a cardinal. Currency, percentages, ordinals, telephone numbers, years in special reading contexts, and alphanumeric identifiers or numbers attached to words (for example `ABC-123` or `word123`) are not expanded automatically. Punctuation is structural input, not a segment to invent an IPA value for.

## IPA limitations

Spellout produces Lao orthography, not IPA. The spoken form then enters the existing IPA-first engine. If that engine cannot establish a segment, tone or target adaptation, its existing unresolved/uncertain status remains; number normalization does not promote a candidate to gold and does not claim independent phonetic accuracy.

## Next acceptance work

- Add explicit modes for dates, times, currency, percentages, ordinals, and digit-by-digit identifiers; align Python code-point offsets with browser UTF-16 offsets.
- Add explicit date, time, currency, percentage, ordinal and digit-by-digit identifier modes.
- Exhaustively test all 10 digit graphemes, all supported digit-string lengths, decimal/grouping/sign boundaries and malformed forms.
- Keep grapheme/orthographic-combination coverage separate from the number-spellout layer.
