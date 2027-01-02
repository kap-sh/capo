"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version_summary

BotVersionSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.bot_version_summary.BotVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotVersionSummaryList:
    import capo_lex_models_v2.types.bot_version_summary

    out: BotVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.bot_version_summary._deserialize_json(item))
    return out
