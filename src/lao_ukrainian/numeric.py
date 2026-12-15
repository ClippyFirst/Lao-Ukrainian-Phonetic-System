"""CLDR-backed Lao numeric spellout before grapheme-to-phoneme analysis.

Rule source: Unicode CLDR common/rbnf/lo.xml, pinned revision
dcd3a6bf709b98824148aac44e2417e3fc12ce94. This module expands only
unambiguous cardinal numeric tokens; it does not assign IPA itself.
"""
from __future__ import annotations

import unicodedata

ZWSP = "\u200b"
ONES = {
    0: "ສູນ", 1: "ໜຶ່ງ", 2: "ສອງ", 3: "ສາມ", 4: "ສີ່",
    5: "ຫ້າ", 6: "ຫົກ", 7: "ເຈັດ", 8: "ແປດ", 9: "ເກົ້າ",
}
SCALES = (
    (1_000_000, "ລ້ານ"),
    (100_000, "ແສນ"),
    (10_000, "ໝື່ນ"),
    (1_000, "ພັນ"),
    (100, "ຮ້ອຍ"),
)


class NumericContextRequired(ValueError):
    """Raised when a digit sequence is not safely interpretable as a cardinal."""


def _cardinal(value: int) -> str:
    if value < 10:
        return ONES[value]
    if value == 10:
        return "ສິບ"
    if value == 20:
        return "ຊາວ"
    if value < 20:
        return "ສິບ" + ZWSP + _alt_one(value - 10)
    if value < 30:
        return "ຊາວ" + ZWSP + _alt_one(value - 20)
    if value < 100:
        return _cardinal(value // 10) + ZWSP + "ສິບ" + (
            ZWSP + _alt_one(value % 10) if value % 10 else ""
        )
    for scale, word in SCALES:
        if value >= scale:
            quotient, remainder = divmod(value, scale)
            return _cardinal(quotient) + ZWSP + word + (
                ZWSP + _cardinal(remainder) if remainder else ""
            )
    raise ValueError("number is outside the supported CLDR Lao spellout range")


def _alt_one(value: int) -> str:
    return "ເອັດ" if value == 1 else _cardinal(value)


def _ascii_digits(token: str) -> str:
    out = []
    families = set()
    for char in token:
        if char.isdecimal():
            codepoint = ord(char)
            if codepoint < 0x80:
                families.add("ascii")
            elif 0x0ED0 <= codepoint <= 0x0ED9:
                families.add("lao")
            else:
                raise NumericContextRequired("only ASCII and Lao decimal digits are supported by this locale ruleset")
            out.append(str(unicodedata.decimal(char)))
        elif char.isdigit():
            raise NumericContextRequired("non-decimal numeric glyph requires an explicit reading mode")
        else:
            out.append(char)
    if len(families) > 1:
        raise NumericContextRequired("mixed digit scripts require an explicit reading mode")
    return "".join(out)

def _parse(token: str) -> tuple[bool, int, str | None]:
    normalized = _ascii_digits(token.strip())
    if not normalized or not any(ch.isdigit() for ch in normalized):
        raise ValueError("expected a numeric token")
    if any(ch in normalized for ch in "/:-+%"):
        raise NumericContextRequired("date, time, range, identifier or signed-context notation requires an explicit reading mode")
    if normalized.count(".") > 1:
        raise NumericContextRequired("multiple decimal separators require an explicit reading mode")
    integer, dot, fraction = normalized.partition(".")
    if "," in integer:
        groups = integer.split(",")
        if not groups[0].isdigit() or not 1 <= len(groups[0]) <= 3 or any(len(g) != 3 or not g.isdigit() for g in groups[1:]):
            raise ValueError("invalid thousands grouping")
        integer = "".join(groups)
    if not integer.isdigit() or (dot and (not fraction or not fraction.isdigit())):
        raise NumericContextRequired("numeric token requires an explicit reading mode")
    value = int(integer)
    if value >= 1_000_000_000_000_000_000:
        raise NumericContextRequired("value exceeds the pinned Lao CLDR spellout range")
    return False, value, fraction if dot else None


def spellout_cardinal(token: str) -> str:
    """Spell an unambiguous Lao cardinal integer/decimal using CLDR forms."""
    negative = token.strip().startswith("-")
    body = token.strip()[1:] if negative else token.strip()
    if negative:
        body = body[1:] if body.startswith("-") else body
    _, value, fraction = _parse(body)
    result = _cardinal(value)
    if fraction is not None:
        result += ZWSP + "ຈຸດ" + ZWSP + ZWSP.join(ONES[int(d)] for d in fraction)
    return ("ລົບ" + ZWSP if negative else "") + result


def expand_numeric_tokens(text: str) -> tuple[str, list[dict]]:
    """Expand standalone cardinal tokens in mixed text; report context-bound forms."""
    import re

    source = str(text)
    protected_patterns = (
        (re.compile(r"(?<!\w)[+-]?\d+(?:\s*(?:[/:-]|[–—])\s*\d+)+(?!\w)"), "date_time_range_phone_or_range"),
        (re.compile(r"(?<![\w-])\d+-[^\W\d_][\w-]*"), "hyphenated_identifier"),
        (re.compile(r"(?i)(?<!\w)(?:https?://|www\.)\S+"), "url"),
        (re.compile(r"(?<!\w)[\w.+-]+@[\w.-]+(?:\.[A-Za-z]{2,})?(?!\w)"), "email_or_handle"),
        (re.compile(r"(?<!\w)@[A-Za-z0-9_]+"), "social_handle"),
        (re.compile(r"(?<!\w)#\d+(?!\w)"), "hashtag_or_identifier"),
        (re.compile(r"(?i)(?<!\w)(?:USD|EUR|GBP|LAK|MMK|KHR|THB|JPY|CNY|VND)\s*\d+(?:,\d{3})*(?:\.\d+)?(?!\w)"), "currency_code"),
        (re.compile(r"(?i)(?<!\w)\d+(?:\.\d+)?(?:st|nd|rd|th)(?!\w)"), "ordinal"),
        (re.compile(r"(?i)(?<!\w)\d+(?:\.\d+)?(?:kg|km|cm|mm|mg|ml|lb|oz|°c|°f)(?!\w)"), "measurement_unit"),
        (re.compile(r"(?<!\w)\d+\s*[+*/=]\s*\d+(?!\w)"), "mathematical_expression"),
        (re.compile(r"(?<!\w)\d+(?:\.\d+){2,}(?!\w)"), "version"),
        (re.compile(r"(?<!\w)(?:[$€£¥]\s*\d+(?:,\d{3})*(?:\.\d+)?|\d+(?:,\d{3})*(?:\.\d+)?\s*[%‰])(?!\w)"), "currency_or_percentage"),
    )
    protected = []
    records = []
    comma_runs = re.compile(r"(?<![\w-])\d+(?:,\d+)+(?!\w)")
    valid_grouping = re.compile(r"\d{1,3}(?:,\d{3})+")
    for match in comma_runs.finditer(source):
        if not valid_grouping.fullmatch(match.group().split(".", 1)[0]):
            protected.append((match.start(), match.end()))
            records.append({
                "source": match.group(), "start": match.start(), "end": match.end(),
                "status": "INVALID", "reason": "invalid thousands grouping",
            })
    for pattern, reason in protected_patterns:
        for match in pattern.finditer(source):
            if any(match.start() < end and match.end() > start for start, end in protected):
                continue
            protected.append((match.start(), match.end()))
            records.append({
                "source": match.group(), "start": match.start(), "end": match.end(),
                "status": "CONTEXT_REQUIRED", "reason": reason,
            })

    pattern = re.compile(r"(?<![\w-])[+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?!\w)")
    replacements = []
    for match in pattern.finditer(source):
        if any(match.start() < end and match.end() > start for start, end in protected):
            continue
        token = match.group()
        try:
            spoken = spellout_cardinal(token)
        except NumericContextRequired as exc:
            records.append({
                "source": token, "start": match.start(), "end": match.end(),
                "status": "CONTEXT_REQUIRED", "reason": str(exc),
            })
        except ValueError as exc:
            records.append({
                "source": token, "start": match.start(), "end": match.end(),
                "status": "INVALID", "reason": str(exc),
            })
        else:
            replacements.append((match.start(), match.end(), spoken))
            records.append({
                "source": token, "start": match.start(), "end": match.end(),
                "status": "EXPANDED", "spoken_form": spoken,
            })

    if not replacements:
        return source, sorted(records, key=lambda item: item["start"])
    pieces = []
    cursor = 0
    for start, end, spoken in replacements:
        pieces.extend((source[cursor:start], spoken))
        cursor = end
    pieces.append(source[cursor:])
    return "".join(pieces), sorted(records, key=lambda item: item["start"])
