"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#WorkloadEstimateUsageItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.workload_estimate_usage_item

WorkloadEstimateUsageItems: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.workload_estimate_usage_item.WorkloadEstimateUsageItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> WorkloadEstimateUsageItems:
    import capo_bcm_pricing_calculator.types.workload_estimate_usage_item

    out: WorkloadEstimateUsageItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.workload_estimate_usage_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out
