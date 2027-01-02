"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotLocaleHistoryEventsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_locale_history_event

BotLocaleHistoryEventsList: TypeAlias = list[
    "capo_lex_models_v2.types.bot_locale_history_event.BotLocaleHistoryEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotLocaleHistoryEventsList:
    import capo_lex_models_v2.types.bot_locale_history_event

    out: BotLocaleHistoryEventsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.bot_locale_history_event._deserialize_json(item)
        )
    return out
