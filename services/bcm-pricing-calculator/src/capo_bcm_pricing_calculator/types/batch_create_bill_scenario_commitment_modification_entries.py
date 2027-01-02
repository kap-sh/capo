"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchCreateBillScenarioCommitmentModificationEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_create_bill_scenario_commitment_modification_entry

BatchCreateBillScenarioCommitmentModificationEntries: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.batch_create_bill_scenario_commitment_modification_entry.BatchCreateBillScenarioCommitmentModificationEntry"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: BatchCreateBillScenarioCommitmentModificationEntries,
) -> list:
    import capo_bcm_pricing_calculator.types.batch_create_bill_scenario_commitment_modification_entry

    out: list = []
    for item in value:
        out.append(
            capo_bcm_pricing_calculator.types.batch_create_bill_scenario_commitment_modification_entry._serialize_aws_json_1_0(
                item
            )
        )
    return out
