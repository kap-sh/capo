"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BillScenarioUsageModificationItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_item

BillScenarioUsageModificationItems: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_item.BillScenarioUsageModificationItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BillScenarioUsageModificationItems:
    import capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_item

    out: BillScenarioUsageModificationItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out
