"""Generated from Smithy shape ``com.amazonaws.costexplorer#ListCostAllocationTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_allocation_tag_list
    import capo_cost_explorer.types.next_page_token


class ListCostAllocationTagsResponse(TypedDict, closed=True):
    cost_allocation_tags: NotRequired[
        "capo_cost_explorer.types.cost_allocation_tag_list.CostAllocationTagList"
    ]
    """<p>A list of cost allocation tags that includes the detailed metadata for each one. </p>"""
    next_token: NotRequired["capo_cost_explorer.types.next_page_token.NextPageToken"]
    """<p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCostAllocationTagsResponse:
    out: ListCostAllocationTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CostAllocationTags") is not None:
        import capo_cost_explorer.types.cost_allocation_tag_list

        out["cost_allocation_tags"] = (
            capo_cost_explorer.types.cost_allocation_tag_list._deserialize_aws_json_1_1(
                data["CostAllocationTags"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
