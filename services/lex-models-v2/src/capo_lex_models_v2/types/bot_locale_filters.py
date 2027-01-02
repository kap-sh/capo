"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotLocaleFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_locale_filter

BotLocaleFilters: TypeAlias = list[
    "capo_lex_models_v2.types.bot_locale_filter.BotLocaleFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BotLocaleFilters) -> list:
    import capo_lex_models_v2.types.bot_locale_filter

    out: list = []
    for item in value:
        out.append(capo_lex_models_v2.types.bot_locale_filter._serialize_json(item))
    return out
