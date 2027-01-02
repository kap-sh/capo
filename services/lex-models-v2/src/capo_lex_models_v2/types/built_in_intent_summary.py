"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BuiltInIntentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.intent_signature


class BuiltInIntentSummary(TypedDict, closed=True):
    intent_signature: NotRequired[
        "capo_lex_models_v2.types.intent_signature.IntentSignature"
    ]
    """<p>The signature of the built-in intent. Use this to specify the parent intent of a derived intent.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description of the intent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BuiltInIntentSummary:
    out: BuiltInIntentSummary = {}  # type: ignore[typeddict-item]
    if data.get("intentSignature") is not None:
        out["intent_signature"] = data["intentSignature"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
