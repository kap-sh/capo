"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#IntentStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.count


class IntentStatistics(TypedDict, closed=True):
    discovered_intent_count: NotRequired["capo_lex_models_v2.types.count.Count"]
    """<p>The number of recommended intents associated with the bot recommendation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IntentStatistics:
    out: IntentStatistics = {}  # type: ignore[typeddict-item]
    if data.get("discoveredIntentCount") is not None:
        out["discovered_intent_count"] = data["discoveredIntentCount"]
    return out
