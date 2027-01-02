"""Generated from Smithy shape ``com.amazonaws.wickr#Bots``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.bot

Bots: TypeAlias = list["capo_wickr.types.bot.Bot"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Bots:
    import capo_wickr.types.bot

    out: Bots = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wickr.types.bot._deserialize_json(item))
    return out
