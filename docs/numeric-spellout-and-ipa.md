# Numeric input → Lao words → IPA

**Status:** PARTIAL; numeric normalization is implemented in Python and browser JavaScript. It is not a complete number-reading system.

## Supported behavior

The Lao numeric adapter expands standalone and embedded cardinal tokens bounded by non-letter boundaries. It accepts Lao digits U+0ED0–U+0ED9 and ASCII digits, signed integers, CLDR decimal spellings, and valid comma-grouped integers. The Python and browser paths preserve the original source token, source span, spoken Lao form, token status, ruleset, and pinned CLDR revision. Browser offsets are UTF-16 code units; Python offsets are Unicode code points.

CLDR locale rules cover 0–9, special 10/20/30 patterns, hundreds, thousands, ten-thousands, hundred-thousands, millions, negative values, and decimal fractions. The engine expands text first, then sends the spoken Lao orthography through structural analysis → phonology → typed IPA → Ukrainian adaptation. An expanded number is not automatically a verified IPA result.

## Evidence and licensing

Source: [CLDR Lao RBNF](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/common/rbnf/lo.xml), pinned commit dcd3a6bf709b98824148aac44e2417e3fc12ce94. The CLDR repository's same-revision [LICENSE](https://github.com/unicode-org/cldr/blob/dcd3a6bf709b98824148aac44e2417e3fc12ce94/LICENSE) identifies Unicode License v3 / SPDX Unicode-3.0. The source is registered as SRC-CLDR-RBNF-LO-2026 in data/evidence/sources.csv.

## Explicitly withheld forms

Dates, times, ranges, phone-like strings, currency and percentage expressions, URLs, email addresses, handles, hashtags, ordinals, measurement expressions, mathematical expressions, malformed grouping, unsupported digit scripts, and attached/alphanumeric identifiers are not guessed as cardinals. They receive context-required/invalid metadata and retain their source text. Dedicated modes are required before these forms can be pronounced deterministically.

## Remaining work

- Add explicit, separately tested reading modes for dates, times, years, currencies, percentages, ordinals, phone numbers, identifiers, and mathematical expressions.
- Unify Python code-point and JavaScript UTF-16 span contracts, or make offset units explicit in every consumer.
- Extend exhaustive digit-token property tests across long inputs, signs, decimals, grouping, mixed scripts, and all protected contexts.
- Keep orthographic coverage and phonetic IPA coverage separate. Unsupported Lao syllable structures and contextual tone realizations remain unresolved unless existing phonology evidence supports them.
