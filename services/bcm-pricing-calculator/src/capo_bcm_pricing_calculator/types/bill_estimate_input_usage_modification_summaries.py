"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BillEstimateInputUsageModificationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_estimate_input_usage_modification_summary

BillEstimateInputUsageModificationSummaries: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.bill_estimate_input_usage_modification_summary.BillEstimateInputUsageModificationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> BillEstimateInputUsageModificationSummaries:
    import capo_bcm_pricing_calculator.types.bill_estimate_input_usage_modification_summary

    out: BillEstimateInputUsageModificationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.bill_estimate_input_usage_modification_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
