const ZWSP = "\u200b";
const ONES = ["ສູນ", "ໜຶ່ງ", "ສອງ", "ສາມ", "ສີ່", "ຫ້າ", "ຫົກ", "ເຈັດ", "ແປດ", "ເກົ້າ"];
const SCALES = [[1000000n,"ລ້ານ"],[100000n,"ແສນ"],[10000n,"ໝື່ນ"],[1000n,"ພັນ"],[100n,"ຮ້ອຍ"]];

export class NumericContextRequired extends Error {
  constructor(message) { super(message); this.name = "NumericContextRequired"; this.code = "NUMERIC_CONTEXT_REQUIRED"; }
}

function cardinal(value) {
  if (value < 10n) return ONES[Number(value)];
  if (value === 10n) return "ສິບ";
  if (value === 20n) return "ຊາວ";
  if (value < 20n) return "ສິບ" + ZWSP + (value - 10n === 1n ? "ເອັດ" : cardinal(value - 10n));
  if (value < 30n) return "ຊາວ" + ZWSP + (value - 20n === 1n ? "ເອັດ" : cardinal(value - 20n));
  if (value < 100n) return cardinal(value / 10n) + ZWSP + "ສິບ" + (value % 10n ? ZWSP + (value % 10n === 1n ? "ເອັດ" : cardinal(value % 10n)) : "");
  for (const [scale, word] of SCALES) {
    if (value >= scale) {
      const quotient = value / scale, remainder = value % scale;
      return cardinal(quotient) + ZWSP + word + (remainder ? ZWSP + cardinal(remainder) : "");
    }
  }
  throw new NumericContextRequired("number exceeds the pinned Lao CLDR spellout range");
}

function asciiDigits(value) {
  const families = new Set();
  let output = "";
  for (const char of value) {
    const cp = char.codePointAt(0);
    if (cp >= 48 && cp <= 57) { families.add("ascii"); output += char; }
    else if (cp >= 0x0ED0 && cp <= 0x0ED9) { families.add("lao"); output += String(cp - 0x0ED0); }
    else if (/\p{Nd}/u.test(char)) throw new NumericContextRequired("only ASCII and Lao digits are supported");
    else if (/\p{N}/u.test(char)) throw new NumericContextRequired("non-decimal numeral requires an explicit reading mode");
    else output += char;
  }
  if (families.size > 1) throw new NumericContextRequired("mixed digit scripts require an explicit reading mode");
  return output;
}

export function spelloutLaoCardinal(token) {
  const raw = String(token ?? "").trim();
  if (!raw) throw new TypeError("expected a numeric token");
  const negative = raw.startsWith("-");
  const value = asciiDigits(negative ? raw.slice(1) : raw);
  if (!/^(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d+)?$/u.test(value)) {
    throw new NumericContextRequired("date, time, range, identifier or malformed numeric notation requires an explicit reading mode");
  }
  const [integerPart, fraction] = value.split(".");
  const integer = integerPart.replace(/,/gu, "");
  let number;
  try { number = BigInt(integer); } catch { throw new NumericContextRequired("invalid cardinal integer"); }
  if (number >= 1000000000000000000n) throw new NumericContextRequired("number exceeds the pinned Lao CLDR spellout range");
  let result = cardinal(number);
  if (fraction !== undefined) result += ZWSP + "ຈຸດ" + ZWSP + [...fraction].map((digit) => ONES[Number(digit)]).join(ZWSP);
  return (negative ? "ລົບ" + ZWSP : "") + result;
}
