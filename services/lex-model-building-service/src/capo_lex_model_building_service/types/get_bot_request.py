"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetBotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.bot_name
    import capo_lex_model_building_service.types.string


class GetBotRequest(TypedDict, closed=True):
    name: "capo_lex_model_building_service.types.bot_name.BotName"
    """<p>The name of the bot. The name is case sensitive. </p>"""
    version_or_alias: "capo_lex_model_building_service.types.string.String"
    """<p>The version or alias of the bot.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetBotRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetBotRequest:
    out: GetBotRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("versionOrAlias") is not None:
        out["version_or_alias"] = data["versionOrAlias"]
    else:
        out["version_or_alias"] = ""
    return out
