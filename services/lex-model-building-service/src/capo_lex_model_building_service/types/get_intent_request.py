"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetIntentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.intent_name
    import capo_lex_model_building_service.types.version


class GetIntentRequest(TypedDict, closed=True):
    name: "capo_lex_model_building_service.types.intent_name.IntentName"
    """<p>The name of the intent. The name is case sensitive. </p>"""
    version: "capo_lex_model_building_service.types.version.Version"
    """<p>The version of the intent.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIntentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetIntentRequest:
    out: GetIntentRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    return out
