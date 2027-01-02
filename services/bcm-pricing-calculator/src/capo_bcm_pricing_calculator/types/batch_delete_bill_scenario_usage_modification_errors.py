"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchDeleteBillScenarioUsageModificationErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_usage_modification_error

BatchDeleteBillScenarioUsageModificationErrors: TypeAlias = list[
    "capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_usage_modification_error.BatchDeleteBillScenarioUsageModificationError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> BatchDeleteBillScenarioUsageModificationErrors:
    import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_usage_modification_error

    out: BatchDeleteBillScenarioUsageModificationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_usage_modification_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out
