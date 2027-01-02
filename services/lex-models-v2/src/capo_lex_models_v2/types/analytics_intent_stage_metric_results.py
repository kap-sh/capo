"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsIntentStageMetricResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_intent_stage_metric_result

AnalyticsIntentStageMetricResults: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_intent_stage_metric_result.AnalyticsIntentStageMetricResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsIntentStageMetricResults:
    import capo_lex_models_v2.types.analytics_intent_stage_metric_result

    out: AnalyticsIntentStageMetricResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.analytics_intent_stage_metric_result._deserialize_json(
                item
            )
        )
    return out
