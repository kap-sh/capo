"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_filter

BotFilters: TypeAlias = list["capo_lex_models_v2.types.bot_filter.BotFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: BotFilters) -> list:
    import capo_lex_models_v2.types.bot_filter

    out: list = []
    for item in value:
        out.append(capo_lex_models_v2.types.bot_filter._serialize_json(item))
    return out
