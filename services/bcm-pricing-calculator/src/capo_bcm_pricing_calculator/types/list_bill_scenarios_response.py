"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillScenariosResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_scenario_summaries
    import capo_bcm_pricing_calculator.types.next_page_token


class ListBillScenariosResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_bcm_pricing_calculator.types.bill_scenario_summaries.BillScenarioSummaries"
    ]
    """<p> The list of bill scenarios for the account. </p>"""
    next_token: NotRequired[
        "capo_bcm_pricing_calculator.types.next_page_token.NextPageToken"
    ]
    """<p> A token to retrieve the next page of results, if any. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListBillScenariosResponse:
    out: ListBillScenariosResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_bcm_pricing_calculator.types.bill_scenario_summaries

        out["items"] = (
            capo_bcm_pricing_calculator.types.bill_scenario_summaries._deserialize_aws_json_1_0(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
