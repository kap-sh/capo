"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchDeleteBillScenarioCommitmentModificationErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_error

BatchDeleteBillScenarioCommitmentModificationErrors: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_error.BatchDeleteBillScenarioCommitmentModificationError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> BatchDeleteBillScenarioCommitmentModificationErrors:
    import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_error

    out: BatchDeleteBillScenarioCommitmentModificationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out
