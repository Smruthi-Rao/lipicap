import re
from typing import List


class Simplifier:
    def __init__(self) -> None:
        self._filler_words = set([
            "basically", "actually", "literally", "like", "you know", "sort of", "kind of",
        ])
        self._replacements = {
            "approximately": "about",
            "utilize": "use",
            "commence": "start",
            "terminate": "end",
            "assistance": "help",
            "require": "need",
        }

    def _split_sentences(self, text: str) -> List[str]:
        parts = re.split(r"([.!?])", text)
        sentences: List[str] = []
        for i in range(0, len(parts), 2):
            body = parts[i].strip()
            if not body:
                continue
            punct = parts[i + 1] if i + 1 < len(parts) else ""
            sentences.append((body + punct).strip())
        return sentences

    def _simplify_sentence(self, s: str, level: str) -> str:
        s_low = s.lower()
        for filler in self._filler_words:
            s_low = re.sub(rf"\b{re.escape(filler)}\b", "", s_low)
        s_low = re.sub(r"\s+", " ", s_low).strip()

        words = s_low.split()
        if level == "basic" and len(words) > 18:
            words = words[:18]
        s_low = " ".join(self._replacements.get(w, w) for w in words)

        if s and s[0].isalpha():
            s_out = s_low[:1].upper() + s_low[1:]
        else:
            s_out = s_low
        if not s_out.endswith(('.', '!', '?')):
            s_out += '.'
        return s_out

    def simplify(self, text: str, level: str = "basic") -> str:
        if not text:
            return ""
        sentences = self._split_sentences(text)
        simple = [self._simplify_sentence(s, level) for s in sentences]
        return " ".join(simple)


