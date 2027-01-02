"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#InvokedIntentSample``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.name


class InvokedIntentSample(TypedDict, closed=True):
    intent_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name of an intent that was invoked.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvokedIntentSample:
    out: InvokedIntentSample = {}  # type: ignore[typeddict-item]
    if data.get("intentName") is not None:
        out["intent_name"] = data["intentName"]
    return out
