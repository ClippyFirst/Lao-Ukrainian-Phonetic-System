const ZWSP = "\u200b";
const ONES = ["ສູນ", "ໜຶ່ງ", "ສອງ", "ສາມ", "ສີ່", "ຫ້າ", "ຫົກ", "ເຈັດ", "ແປດ", "ເກົ້າ"];
const SCALES = [[1000000,"ລ້ານ"],[100000,"ແສນ"],[10000,"ໝື່ນ"],[1000,"ພັນ"],[100,"ຮ້ອຍ"]];

export class NumericContextRequired extends Error {
  constructor(message) { super(message); this.name = "NumericContextRequired"; this.code = "NUMERIC_CONTEXT_REQUIRED"; }
}

function cardinal(value) {
  if (value < 10) return ONES[value];
  if (value === 10) return "ສິບ";
  if (value === 20) return "ຊາວ";
  if (value < 20) return "ສິບ" + ZWSP + (value - 10 === 1 ? "ເອັດ" : cardinal(value - 10));
  if (value < 30) return "ຊາວ" + ZWSP + (value - 20 === 1 ? "ເອັດ" : cardinal(value - 20));
  if (value < 100) return cardinal(Math.floor(value / 10)) + "ສິບ" + (value % 10 ? ZWSP + (value % 10 === 1 ? "ເອັດ" : cardinal(value % 10)) : "");
  for (const [scale, word] of SCALES) {
    if (value >= scale) {
      const quotient = Math.floor(value / scale), remainder = value % scale;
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
  const number = Number(integer);
  if (!Number.isSafeInteger(number) || number >= 1e18) throw new NumericContextRequired("number exceeds safe exact-integer range");
  let result = cardinal(number);
  if (fraction !== undefined) result += ZWSP + "ຈຸດ" + ZWSP + [...fraction].map((digit) => ONES[Number(digit)]).join(ZWSP);
  return (negative ? "ລົບ" + ZWSP : "") + result;
}
