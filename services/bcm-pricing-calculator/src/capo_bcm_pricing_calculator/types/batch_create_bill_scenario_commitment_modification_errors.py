"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchCreateBillScenarioCommitmentModificationErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_create_bill_scenario_commitment_modification_error

BatchCreateBillScenarioCommitmentModificationErrors: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.batch_create_bill_scenario_commitment_modification_error.BatchCreateBillScenarioCommitmentModificationError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> BatchCreateBillScenarioCommitmentModificationErrors:
    import capo_bcm_pricing_calculator.types.batch_create_bill_scenario_commitment_modification_error

    out: BatchCreateBillScenarioCommitmentModificationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.batch_create_bill_scenario_commitment_modification_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out
