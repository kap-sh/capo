"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BillScenarioCommitmentModificationItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_scenario_commitment_modification_item

BillScenarioCommitmentModificationItems: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.bill_scenario_commitment_modification_item.BillScenarioCommitmentModificationItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BillScenarioCommitmentModificationItems:
    import capo_bcm_pricing_calculator.types.bill_scenario_commitment_modification_item

    out: BillScenarioCommitmentModificationItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.bill_scenario_commitment_modification_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out
