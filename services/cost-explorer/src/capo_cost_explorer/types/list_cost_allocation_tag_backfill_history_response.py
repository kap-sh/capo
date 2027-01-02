"""Generated from Smithy shape ``com.amazonaws.costexplorer#ListCostAllocationTagBackfillHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_allocation_tag_backfill_request_list
    import capo_cost_explorer.types.next_page_token


class ListCostAllocationTagBackfillHistoryResponse(TypedDict, closed=True):
    backfill_requests: NotRequired[
        "capo_cost_explorer.types.cost_allocation_tag_backfill_request_list.CostAllocationTagBackfillRequestList"
    ]
    """<p> The list of historical cost allocation tag backfill requests. </p>"""
    next_token: NotRequired["capo_cost_explorer.types.next_page_token.NextPageToken"]
    """<p> The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListCostAllocationTagBackfillHistoryResponse:
    out: ListCostAllocationTagBackfillHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("BackfillRequests") is not None:
        import capo_cost_explorer.types.cost_allocation_tag_backfill_request_list

        out["backfill_requests"] = (
            capo_cost_explorer.types.cost_allocation_tag_backfill_request_list._deserialize_aws_json_1_1(
                data["BackfillRequests"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
