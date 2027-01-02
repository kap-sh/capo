"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsUtteranceAttributeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.name


class AnalyticsUtteranceAttributeResult(TypedDict, closed=True):
    last_used_intent: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The intent that the bot mapped the utterance to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyticsUtteranceAttributeResult:
    out: AnalyticsUtteranceAttributeResult = {}  # type: ignore[typeddict-item]
    if data.get("lastUsedIntent") is not None:
        out["last_used_intent"] = data["lastUsedIntent"]
    return out
