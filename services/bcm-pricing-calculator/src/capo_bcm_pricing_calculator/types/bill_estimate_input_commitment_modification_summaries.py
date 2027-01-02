"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BillEstimateInputCommitmentModificationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_estimate_input_commitment_modification_summary

BillEstimateInputCommitmentModificationSummaries: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.bill_estimate_input_commitment_modification_summary.BillEstimateInputCommitmentModificationSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> BillEstimateInputCommitmentModificationSummaries:
    import capo_bcm_pricing_calculator.types.bill_estimate_input_commitment_modification_summary

    out: BillEstimateInputCommitmentModificationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.bill_estimate_input_commitment_modification_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
