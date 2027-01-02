"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchCreateWorkloadEstimateUsageErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_create_workload_estimate_usage_error

BatchCreateWorkloadEstimateUsageErrors: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.batch_create_workload_estimate_usage_error.BatchCreateWorkloadEstimateUsageError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BatchCreateWorkloadEstimateUsageErrors:
    import capo_bcm_pricing_calculator.types.batch_create_workload_estimate_usage_error

    out: BatchCreateWorkloadEstimateUsageErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.batch_create_workload_estimate_usage_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out
