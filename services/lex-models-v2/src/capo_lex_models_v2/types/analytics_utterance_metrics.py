"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsUtteranceMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_utterance_metric

AnalyticsUtteranceMetrics: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_utterance_metric.AnalyticsUtteranceMetric"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsUtteranceMetrics) -> list:
    import capo_lex_models_v2.types.analytics_utterance_metric

    out: list = []
    for item in value:
        out.append(
            capo_lex_models_v2.types.analytics_utterance_metric._serialize_json(item)
        )
    return out
