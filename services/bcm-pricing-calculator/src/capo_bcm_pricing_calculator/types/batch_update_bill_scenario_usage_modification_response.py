"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchUpdateBillScenarioUsageModificationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_errors
    import capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items


class BatchUpdateBillScenarioUsageModificationResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items.BillScenarioUsageModificationItems"
    ]
    """<p> Returns the list of successful usage line items that were updated for a Bill Scenario. </p>"""
    errors: NotRequired[
        "capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_errors.BatchUpdateBillScenarioUsageModificationErrors"
    ]
    """<p> Returns the list of error reasons and usage line item IDs that couldn't be updated for the Bill Scenario. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(
    value: BatchUpdateBillScenarioUsageModificationResponse,
) -> dict:
    out: dict = {}
    if "items" in value:
        import capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items

        out["items"] = (
            capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items.serialize_aws_json_1_0(
                value["items"]
            )
        )
    if "errors" in value:
        import capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_errors

        out["errors"] = (
            capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_errors.serialize_aws_json_1_0(
                value["errors"]
            )
        )
    return out


def deserialize_aws_json_1_0(
    data: dict,
) -> BatchUpdateBillScenarioUsageModificationResponse:
    out: BatchUpdateBillScenarioUsageModificationResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items

        out["items"] = (
            capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items.deserialize_aws_json_1_0(
                data["items"]
            )
        )
    if data.get("errors") is not None:
        import capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_errors

        out["errors"] = (
            capo_bcm_pricing_calculator.types.batch_update_bill_scenario_usage_modification_errors.deserialize_aws_json_1_0(
                data["errors"]
            )
        )
    return out
