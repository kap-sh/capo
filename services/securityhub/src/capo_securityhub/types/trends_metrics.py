"""Generated from Smithy shape ``com.amazonaws.securityhub#TrendsMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.trends_metrics_result

TrendsMetrics: TypeAlias = list[
    "capo_securityhub.types.trends_metrics_result.TrendsMetricsResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TrendsMetrics:
    import capo_securityhub.types.trends_metrics_result

    out: TrendsMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.trends_metrics_result._deserialize_json(item))
    return out
