"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchDeleteBillScenarioUsageModificationEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.resource_id

BatchDeleteBillScenarioUsageModificationEntries: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.resource_id.ResourceId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: BatchDeleteBillScenarioUsageModificationEntries,
) -> list:
    return list(value)
