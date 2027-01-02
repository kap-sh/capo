"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsIntentStageFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_intent_stage_filter

AnalyticsIntentStageFilters: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_intent_stage_filter.AnalyticsIntentStageFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsIntentStageFilters) -> list:
    import capo_lex_models_v2.types.analytics_intent_stage_filter

    out: list = []
    for item in value:
        out.append(
            capo_lex_models_v2.types.analytics_intent_stage_filter._serialize_json(item)
        )
    return out
