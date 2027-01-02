"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillScenarioUsageModificationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items
    import capo_bcm_pricing_calculator.types.next_page_token


class ListBillScenarioUsageModificationsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items.BillScenarioUsageModificationItems"
    ]
    """<p> The list of usage modifications associated with the bill scenario. </p>"""
    next_token: NotRequired[
        "capo_bcm_pricing_calculator.types.next_page_token.NextPageToken"
    ]
    """<p> A token to retrieve the next page of results, if any. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListBillScenarioUsageModificationsResponse:
    out: ListBillScenarioUsageModificationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items

        out["items"] = (
            capo_bcm_pricing_calculator.types.bill_scenario_usage_modification_items._deserialize_aws_json_1_0(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
