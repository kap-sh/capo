"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetBotChannelAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.alias_name
    import capo_lex_model_building_service.types.bot_channel_name
    import capo_lex_model_building_service.types.bot_name


class GetBotChannelAssociationRequest(TypedDict, closed=True):
    name: "capo_lex_model_building_service.types.bot_channel_name.BotChannelName"
    """<p>The name of the association between the bot and the channel. The name is case sensitive. </p>"""
    bot_name: "capo_lex_model_building_service.types.bot_name.BotName"
    """<p>The name of the Amazon Lex bot.</p>"""
    bot_alias: "capo_lex_model_building_service.types.alias_name.AliasName"
    """<p>An alias pointing to the specific version of the Amazon Lex bot to which this association is being made.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetBotChannelAssociationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetBotChannelAssociationRequest:
    out: GetBotChannelAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("botName") is not None:
        out["bot_name"] = data["botName"]
    else:
        out["bot_name"] = ""
    if data.get("botAlias") is not None:
        out["bot_alias"] = data["botAlias"]
    else:
        out["bot_alias"] = ""
    return out
