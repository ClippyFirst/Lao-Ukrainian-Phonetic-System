from .data import load_registry
from .mekongphon_reference_profile import apply_ipa_profile, DEFAULT_ENGINE_PROFILE

MARKS={"່":"mai_ek","້":"mai_tho","໊":"mai_ti","໋":"mai_catawa",None:"none"}

def classify_syllable_type(vowel, coda, registry=None):
    """Classify live/dead from the phonological rhyme.

    In the Vientiane-oriented model, stop/glottal finals and short
    monophthongs are dead. Long monophthongs, diphthong rhymes and
    sonorant-final rhymes are live; vowel length alone is not enough to
    classify an open diphthong or a nasal-final AM rhyme. An unclassified
    written coda is not treated as an open syllable.
    """
    r=registry if registry is not None else load_registry()
    if coda:
        cr=r["consonants"].get(coda)
        # A present but unclassified coda is not evidence for either the
        # live or checked rhyme class. Do not fall through to open-rhyme
        # classification, which could otherwise select a lexical tone rule.
        if not cr or not cr.get("ipa_final"):
            return None
        final=cr["ipa_final"]
        if final in {"p","t","k","ʔ"}: return "dead"
        if final in {"m","n","ŋ","w","j","l","r"}: return "live"
        return None
    if vowel:
        # A diphthong is a VV rhyme and can form an open/live syllable even
        # when its registry length label is "short". AM already contains a
        # nasal coda, represented by coda_class in the canonical vowel row.
        if vowel.get("nucleus_type") == "diphthong" or vowel.get("coda_class") == "nasal":
            return "live"
        # Ueda's Vientiane analysis permits open syllables only with long
        # vowels or diphthongs. A short open monophthong is not a checked
        # syllable: it is either a minor-syllable/context case or unresolved.
        # Do not feed it into the dead-short tone rows.
        if vowel.get("length") == "short":
            return None
        return "live"
    return None

def determine_tone(onset, vowel, coda, tone_mark, onset_class=None, registry=None):
    r=registry if registry is not None else load_registry()
    cr=r["consonants"].get(onset or "")
    if not cr or not vowel: return (None,"ANALYSIS DEPENDENT",[])
    st=classify_syllable_type(vowel,coda,r)
    # Wildcard tone rows may generalize across known live/dead rhymes, but
    # must never turn an unresolved rhyme into an established lexical tone.
    if st is None:
        return None,"ANALYSIS DEPENDENT",["TONE-NOT-ESTABLISHED-FOR-COMBINATION"]
    mark=MARKS.get(tone_mark,"unknown")
    cls=onset_class or cr["class"]
    key=(cls,st,vowel["length"],mark)
    for candidate in (key, (cls,st,"*",mark), (cls,"*", "*",mark)):
        for rule in r["tone_rules"]:
            if (rule["class"],rule["syllable_type"],rule["length"],rule["tone_mark"])==candidate:
                return rule["tone"],rule["status"],[rule["rule_id"]]
    return None,"ANALYSIS DEPENDENT",["TONE-NOT-ESTABLISHED-FOR-COMBINATION"]

def phonologize(parsed, registry=None, ipa_profile=DEFAULT_ENGINE_PROFILE):
    r=registry if registry is not None else load_registry(); o=r["consonants"].get(parsed["onset"] or ""); v=parsed["vowel"]
    if not o or not v: return None,[],"ANALYSIS DEPENDENT",None
    coda=parsed["coda"]
    coda_ipa=(r["consonants"].get(coda,{}).get("ipa_final") or "") if coda else ""

    # ອ is a middle-class vowel carrier. With an overt vowel it is normally
    # silent; in a closed syllable the spelling ອ itself can represent /ɔː/.
    onset_ipa=parsed.get("onset_ipa")
    if onset_ipa is None:
        onset_ipa="" if parsed["onset"]=="ອ" else (o["ipa_initial"] or "")
    tone,status,rules=determine_tone(
        parsed["onset"], v, coda, parsed["tone_mark"],
        parsed.get("onset_class"), registry=r,
    )
    onset_ipa, vowel_ipa, coda_ipa, profile_rules = apply_ipa_profile(
        parsed, onset_ipa, v["ipa"], coda_ipa, ipa_profile
    )
    ipa=onset_ipa+vowel_ipa+coda_ipa
    return ipa,rules+profile_rules+([f"TONE:{tone}"] if tone else []),status,tone



def connected_speech_tone_variants(tone: str | None, *, non_final_connected: bool = False) -> tuple[str, ...]:
    """Return source-reported Vientiane surface-contour alternatives, not a prediction.

    Ueda (1994, pp. 106–110) reports [24], [23] and [22] variation for the
    low-rising category in non-final/connected contexts. The five-category
    lexical tone remains unchanged; the function exposes alternatives only
    when the caller explicitly supplies that prosodic context.
    """
    if not non_final_connected or tone != "low-rising":
        return ()
    return ("˨˦", "˨˧", "˨˨")
