"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsSessionMetricResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_session_metric_result

AnalyticsSessionMetricResults: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_session_metric_result.AnalyticsSessionMetricResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalyticsSessionMetricResults:
    import capo_lex_models_v2.types.analytics_session_metric_result

    out: AnalyticsSessionMetricResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_models_v2.types.analytics_session_metric_result._deserialize_json(
                item
            )
        )
    return out
