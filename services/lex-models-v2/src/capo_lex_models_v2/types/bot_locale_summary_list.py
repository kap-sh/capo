"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotLocaleSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_locale_summary

BotLocaleSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.bot_locale_summary.BotLocaleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotLocaleSummaryList:
    import capo_lex_models_v2.types.bot_locale_summary

    out: BotLocaleSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.bot_locale_summary._deserialize_json(item))
    return out
