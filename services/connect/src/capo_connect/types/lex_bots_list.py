"""Generated from Smithy shape ``com.amazonaws.connect#LexBotsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.lex_bot

LexBotsList: TypeAlias = list["capo_connect.types.lex_bot.LexBot"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LexBotsList:
    import capo_connect.types.lex_bot

    out: LexBotsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.lex_bot._deserialize_json(item))
    return out
