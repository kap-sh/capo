"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#ListBillEstimateLineItemsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.list_bill_estimate_line_items_filters
    import capo_bcm_pricing_calculator.types.max_results
    import capo_bcm_pricing_calculator.types.next_page_token
    import capo_bcm_pricing_calculator.types.resource_id


class ListBillEstimateLineItemsRequest(TypedDict, closed=True):
    bill_estimate_id: "capo_bcm_pricing_calculator.types.resource_id.ResourceId"
    """<p> The unique identifier of the bill estimate to list line items for. </p>"""
    filters: NotRequired[
        "capo_bcm_pricing_calculator.types.list_bill_estimate_line_items_filters.ListBillEstimateLineItemsFilters"
    ]
    """<p> Filters to apply to the list of line items. </p>"""
    next_token: NotRequired[
        "capo_bcm_pricing_calculator.types.next_page_token.NextPageToken"
    ]
    """<p> A token to retrieve the next page of results. </p>"""
    max_results: NotRequired["capo_bcm_pricing_calculator.types.max_results.MaxResults"]
    """<p> The maximum number of results to return per page. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListBillEstimateLineItemsRequest) -> dict:
    out: dict = {}
    out["billEstimateId"] = value["bill_estimate_id"]
    if "filters" in value:
        import capo_bcm_pricing_calculator.types.list_bill_estimate_line_items_filters

        out["filters"] = (
            capo_bcm_pricing_calculator.types.list_bill_estimate_line_items_filters._serialize_aws_json_1_0(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
