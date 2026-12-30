"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsUtteranceMetricResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_utterance_metric_result

AnalyticsUtteranceMetricResults: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_utterance_metric_result.AnalyticsUtteranceMetricResult"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AnalyticsUtteranceMetricResults:
    import capo_lex_models_v2.types.analytics_utterance_metric_result

    out: AnalyticsUtteranceMetricResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.analytics_utterance_metric_result.deserialize_json(
                item
            )
        )
    return out
