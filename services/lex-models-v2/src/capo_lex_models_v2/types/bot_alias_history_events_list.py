"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotAliasHistoryEventsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_alias_history_event

BotAliasHistoryEventsList: TypeAlias = list[
    "capo_lex_models_v2.types.bot_alias_history_event.BotAliasHistoryEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotAliasHistoryEventsList:
    import capo_lex_models_v2.types.bot_alias_history_event

    out: BotAliasHistoryEventsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.bot_alias_history_event._deserialize_json(item)
        )
    return out
