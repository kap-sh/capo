"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#EfficiencyMetricsByGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.efficiency_metrics_by_group

EfficiencyMetricsByGroupList: TypeAlias = list[
    "capo_cost_optimization_hub.types.efficiency_metrics_by_group.EfficiencyMetricsByGroup"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EfficiencyMetricsByGroupList:
    import capo_cost_optimization_hub.types.efficiency_metrics_by_group

    out: EfficiencyMetricsByGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_optimization_hub.types.efficiency_metrics_by_group._deserialize_aws_json_1_0(
                item
            )
        )
    return out
