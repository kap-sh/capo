"""Generated from Smithy shape ``com.amazonaws.chime#BotList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.bot

BotList: TypeAlias = list["capo_chime.types.bot.Bot"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotList:
    import capo_chime.types.bot

    out: BotList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.bot._deserialize_json(item))
    return out


def _redact_sensitive(value: BotList) -> list[Any]:
    import capo_chime.types.bot

    return [capo_chime.types.bot._redact_sensitive(item) for item in value]
