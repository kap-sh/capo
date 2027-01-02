"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchUpdateBillScenarioUsageModificationErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_error

BatchUpdateBillScenarioUsageModificationErrors: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_error.BatchUpdateBillScenarioUsageModificationError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> BatchUpdateBillScenarioUsageModificationErrors:
    import capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_error

    out: BatchUpdateBillScenarioUsageModificationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out
