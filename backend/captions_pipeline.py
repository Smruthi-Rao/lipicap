from typing import Any, Dict, List
import os

from .nlp.simplifier import Simplifier
from .nlp.translator import Translator


class CaptionPipeline:
    def __init__(self) -> None:
        self.simplifier = Simplifier()
        # Set TRANSLATION_PROVIDER=google to enable online translations
        self.translator = Translator(provider=os.getenv("TRANSLATION_PROVIDER", "rule"))

    async def process_message(self, message: Dict[str, Any]) -> Dict[str, Any]:
        # Expected message:
        # {
        #   type: "interim" | "final",
        #   text: str,
        #   source_lang: str (e.g., "en-IN"),
        #   targets: ["hi", "bn", ...],
        #   simplify: bool,
        #   reading_level: str ("basic"|"standard")
        # }
        msg_type = message.get("type", "interim")
        text = (message.get("text") or "").strip()
        source_lang = message.get("source_lang", "en")
        targets: List[str] = message.get("targets") or []
        simplify = bool(message.get("simplify", True))
        reading_level = message.get("reading_level", "basic")

        simplified = self.simplifier.simplify(text, level=reading_level) if simplify else text

        outputs: Dict[str, str] = {}
        if not targets:
            outputs[source_lang.split("-")[0]] = simplified
        else:
            for tgt in targets:
                outputs[tgt] = self.translator.translate(simplified, source_lang=source_lang, target_lang=tgt)

        return {
            "type": msg_type,
            "source_lang": source_lang,
            "simplified": simplified,
            "captions": outputs,
        }


