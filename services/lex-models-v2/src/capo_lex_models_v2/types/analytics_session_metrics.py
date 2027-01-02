"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsSessionMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_session_metric

AnalyticsSessionMetrics: TypeAlias = list[
    "capo_lex_models_v2.types.analytics_session_metric.AnalyticsSessionMetric"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsSessionMetrics) -> list:
    import capo_lex_models_v2.types.analytics_session_metric

    out: list = []
    for item in value:
        out.append(
            capo_lex_models_v2.types.analytics_session_metric._serialize_json(item)
        )
    return out
