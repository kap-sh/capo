"""Generated from Smithy shape ``com.amazonaws.connect#LexBotConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.lex_bot_config

LexBotConfigList: TypeAlias = list["capo_connect.types.lex_bot_config.LexBotConfig"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LexBotConfigList:
    import capo_connect.types.lex_bot_config

    out: LexBotConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.lex_bot_config._deserialize_json(item))
    return out
