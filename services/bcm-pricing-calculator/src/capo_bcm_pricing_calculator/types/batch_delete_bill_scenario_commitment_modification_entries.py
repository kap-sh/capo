"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchDeleteBillScenarioCommitmentModificationEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.resource_id

BatchDeleteBillScenarioCommitmentModificationEntries: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.resource_id.ResourceId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: BatchDeleteBillScenarioCommitmentModificationEntries,
) -> list:
    return list(value)
