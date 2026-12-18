"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeBotResourceGenerationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id


class DescribeBotResourceGenerationRequest(TypedDict, closed=True):
    bot_id: "capo_lex_models_v2.types.id.Id"
    """<p>The unique identifier of the bot for which to return the generation details.</p>"""
    bot_version: "capo_lex_models_v2.types.bot_version.BotVersion"
    """<p>The version of the bot for which to return the generation details.</p>"""
    locale_id: "capo_lex_models_v2.types.locale_id.LocaleId"
    """<p>The locale of the bot for which to return the generation details.</p>"""
    generation_id: "capo_lex_models_v2.types.id.Id"
    """<p>The unique identifier of the generation request for which to return the generation details.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeBotResourceGenerationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeBotResourceGenerationRequest:
    out: DescribeBotResourceGenerationRequest = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    else:
        out["bot_id"] = ""
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    else:
        out["bot_version"] = ""
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    else:
        out["locale_id"] = ""
    if data.get("generationId") is not None:
        out["generation_id"] = data["generationId"]
    else:
        out["generation_id"] = ""
    return out
