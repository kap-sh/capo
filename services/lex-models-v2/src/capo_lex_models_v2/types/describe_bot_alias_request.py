"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeBotAliasRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_alias_id
    import capo_lex_models_v2.types.id


class DescribeBotAliasRequest(TypedDict, closed=True):
    bot_alias_id: "capo_lex_models_v2.types.bot_alias_id.BotAliasId"
    """<p>The identifier of the bot alias to describe.</p>"""
    bot_id: "capo_lex_models_v2.types.id.Id"
    """<p>The identifier of the bot associated with the bot alias to describe.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeBotAliasRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeBotAliasRequest:
    out: DescribeBotAliasRequest = {}  # type: ignore[typeddict-item]
    if data.get("botAliasId") is not None:
        out["bot_alias_id"] = data["botAliasId"]
    else:
        out["bot_alias_id"] = ""
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    else:
        out["bot_id"] = ""
    return out
