"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BillEstimateCommitmentSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_estimate_commitment_summary

BillEstimateCommitmentSummaries: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.bill_estimate_commitment_summary.BillEstimateCommitmentSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BillEstimateCommitmentSummaries:
    import capo_bcm_pricing_calculator.types.bill_estimate_commitment_summary

    out: BillEstimateCommitmentSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.bill_estimate_commitment_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
