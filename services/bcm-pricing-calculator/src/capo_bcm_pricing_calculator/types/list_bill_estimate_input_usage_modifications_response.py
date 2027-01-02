"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillEstimateInputUsageModificationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.bill_estimate_input_usage_modification_summaries
    import capo_bcm_pricing_calculator.types.next_page_token


class ListBillEstimateInputUsageModificationsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_bcm_pricing_calculator.types.bill_estimate_input_usage_modification_summaries.BillEstimateInputUsageModificationSummaries"
    ]
    """<p> The list of input usage modifications associated with the bill estimate. </p>"""
    next_token: NotRequired[
        "capo_bcm_pricing_calculator.types.next_page_token.NextPageToken"
    ]
    """<p> A token to retrieve the next page of results, if any. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> ListBillEstimateInputUsageModificationsResponse:
    out: ListBillEstimateInputUsageModificationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_bcm_pricing_calculator.types.bill_estimate_input_usage_modification_summaries

        out["items"] = (
            capo_bcm_pricing_calculator.types.bill_estimate_input_usage_modification_summaries._deserialize_aws_json_1_0(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
