"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotRecommendationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_recommendation_summary

BotRecommendationSummaryList: TypeAlias = list[
    "capo_lex_models_v2.types.bot_recommendation_summary.BotRecommendationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BotRecommendationSummaryList:
    import capo_lex_models_v2.types.bot_recommendation_summary

    out: BotRecommendationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.bot_recommendation_summary._deserialize_json(item)
        )
    return out
