"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchDeleteBillScenarioUsageModificationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_usage_modification_errors


class BatchDeleteBillScenarioUsageModificationResponse(TypedDict, closed=True):
    errors: NotRequired[
        "capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_usage_modification_errors.BatchDeleteBillScenarioUsageModificationErrors"
    ]
    """<p> Returns the list of errors reason and the usage item keys that can't be deleted from the Bill Scenario. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> BatchDeleteBillScenarioUsageModificationResponse:
    out: BatchDeleteBillScenarioUsageModificationResponse = {}  # type: ignore[typeddict-item]
    if data.get("errors") is not None:
        import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_usage_modification_errors

        out["errors"] = (
            capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_usage_modification_errors._deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out
