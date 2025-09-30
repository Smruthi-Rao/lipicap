from typing import Dict

try:
    from deep_translator import GoogleTranslator  # type: ignore
except Exception:  # pragma: no cover
    GoogleTranslator = None  # type: ignore


RULE_DICTIONARY: Dict[str, Dict[str, str]] = {
    "hi": {"hello": "नमस्ते", "yes": "हाँ", "no": "नहीं"},
    "bn": {"hello": "হ্যালো", "yes": "হ্যাঁ", "no": "না"},
    "ta": {"hello": "வணக்கம்", "yes": "ஆம்", "no": "இல்லை"},
    "te": {"hello": "నమస్తే", "yes": "అవును", "no": "కాదు"},
    "mr": {"hello": "नमस्कार", "yes": "हो", "no": "नाही"},
    "gu": {"hello": "નમસ્તે", "yes": "હા", "no": "ના"},
    "kn": {"hello": "ನಮಸ್ಕಾರ", "yes": "ಹೌದು", "no": "ಇಲ್ಲ"},
    "ml": {"hello": "നമस्‌കരം", "yes": "അതെ", "no": "ഇല്ല"},
    "pa": {"hello": "ਸਤ ਸ੍ਰੀ ਅਕਾਲ", "yes": "ਹਾਂ", "no": "ਨਹੀਂ"},
}


class Translator:
    def __init__(self, provider: str = "rule") -> None:
        self.provider = provider

    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        if not text:
            return ""
        tgt = (target_lang or "en").split("-")[0]
        if self.provider == "google" and GoogleTranslator is not None:
            try:
                # Map source like en-IN -> en for better compatibility
                src = (source_lang or "auto").split("-")[0]
                return GoogleTranslator(source=src, target=tgt).translate(text)
            except Exception:
                # Fall back to rule dictionary on failures
                pass
        # Rule-based fallback
        out_words = []
        for w in text.split():
            lw = w.lower().strip(".,!?")
            out_words.append(RULE_DICTIONARY.get(tgt, {}).get(lw, w))
        return " ".join(out_words)


