"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#UsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.usage

UsageList: TypeAlias = list["capo_cost_optimization_hub.types.usage.Usage"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> UsageList:
    import capo_cost_optimization_hub.types.usage

    out: UsageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_optimization_hub.types.usage._deserialize_aws_json_1_0(item)
        )
    return out
