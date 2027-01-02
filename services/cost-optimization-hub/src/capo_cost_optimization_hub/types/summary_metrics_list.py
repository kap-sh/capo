"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#SummaryMetricsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.summary_metrics

SummaryMetricsList: TypeAlias = list[
    "capo_cost_optimization_hub.types.summary_metrics.SummaryMetrics"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SummaryMetricsList) -> list:
    import capo_cost_optimization_hub.types.summary_metrics

    out: list = []
    for item in value:
        out.append(
            capo_cost_optimization_hub.types.summary_metrics._serialize_aws_json_1_0(
                item
            )
        )
    return out
