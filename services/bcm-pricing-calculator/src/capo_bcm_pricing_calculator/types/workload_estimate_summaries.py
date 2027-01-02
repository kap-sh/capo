"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#WorkloadEstimateSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.workload_estimate_summary

WorkloadEstimateSummaries: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.workload_estimate_summary.WorkloadEstimateSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> WorkloadEstimateSummaries:
    import capo_bcm_pricing_calculator.types.workload_estimate_summary

    out: WorkloadEstimateSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.workload_estimate_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
