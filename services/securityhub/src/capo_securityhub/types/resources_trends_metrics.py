"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourcesTrendsMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.resources_trends_metrics_result

ResourcesTrendsMetrics: TypeAlias = list[
    "capo_securityhub.types.resources_trends_metrics_result.ResourcesTrendsMetricsResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResourcesTrendsMetrics:
    import capo_securityhub.types.resources_trends_metrics_result

    out: ResourcesTrendsMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.resources_trends_metrics_result._deserialize_json(
                item
            )
        )
    return out
