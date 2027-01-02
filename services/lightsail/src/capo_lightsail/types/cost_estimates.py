"""Generated from Smithy shape ``com.amazonaws.lightsail#CostEstimates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.cost_estimate

CostEstimates: TypeAlias = list["capo_lightsail.types.cost_estimate.CostEstimate"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CostEstimates:
    import capo_lightsail.types.cost_estimate

    out: CostEstimates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.cost_estimate._deserialize_aws_json_1_1(item))
    return out
