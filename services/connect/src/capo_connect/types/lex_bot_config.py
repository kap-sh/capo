"""Generated from Smithy shape ``com.amazonaws.connect#LexBotConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.lex_bot
    import capo_connect.types.lex_v2_bot


class LexBotConfig(TypedDict, closed=True):
    lex_bot: NotRequired["capo_connect.types.lex_bot.LexBot"]
    lex_v2_bot: NotRequired["capo_connect.types.lex_v2_bot.LexV2Bot"]
    """<p>Configuration information of an Amazon Lex V2 bot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LexBotConfig:
    out: LexBotConfig = {}  # type: ignore[typeddict-item]
    if data.get("LexBot") is not None:
        import capo_connect.types.lex_bot

        out["lex_bot"] = capo_connect.types.lex_bot._deserialize_json(data["LexBot"])
    if data.get("LexV2Bot") is not None:
        import capo_connect.types.lex_v2_bot

        out["lex_v2_bot"] = capo_connect.types.lex_v2_bot._deserialize_json(
            data["LexV2Bot"]
        )
    return out
