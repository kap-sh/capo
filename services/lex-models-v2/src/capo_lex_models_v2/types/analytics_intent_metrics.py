"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsIntentMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_intent_metric

AnalyticsIntentMetrics: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_intent_metric.AnalyticsIntentMetric"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsIntentMetrics) -> list:
    import capo_lex_models_v2.types.analytics_intent_metric

    out: list = []
    for item in value:
        out.append(
            capo_lex_models_v2.types.analytics_intent_metric._serialize_json(item)
        )
    return out
