"""Generated from Smithy shape ``com.amazonaws.costexplorer#ListCostAllocationTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_allocation_tag_key_list
    import capo_cost_explorer.types.cost_allocation_tag_status
    import capo_cost_explorer.types.cost_allocation_tag_type
    import capo_cost_explorer.types.cost_allocation_tags_max_results
    import capo_cost_explorer.types.next_page_token


class ListCostAllocationTagsRequest(TypedDict, closed=True):
    status: NotRequired[
        "capo_cost_explorer.types.cost_allocation_tag_status.CostAllocationTagStatus"
    ]
    """<p>The status of cost allocation tag keys that are returned for this request. </p>"""
    tag_keys: NotRequired[
        "capo_cost_explorer.types.cost_allocation_tag_key_list.CostAllocationTagKeyList"
    ]
    """<p>The request returns only the cost allocation tag keys in this list. Each key must match exactly, including case and any prefix. List each key only once. Otherwise, the request fails with a <code>ValidationException</code>.</p>"""
    type: NotRequired[
        "capo_cost_explorer.types.cost_allocation_tag_type.CostAllocationTagType"
    ]
    """<p>The request returns only <code>CostAllocationTag</code> objects of this type. The tag type depends on the key:</p> <dl> <dt>AWSGenerated</dt> <dd> <p>The key starts with <code>aws:</code>. Amazon Web Services defines and applies these tags to supported Amazon Web Services resources for cost allocation purposes.</p> </dd> <dt>UserDefined</dt> <dd> <p>The key doesn't start with <code>aws:</code>.</p> </dd> </dl>"""
    next_token: NotRequired["capo_cost_explorer.types.next_page_token.NextPageToken"]
    """<p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>"""
    max_results: NotRequired[
        "capo_cost_explorer.types.cost_allocation_tags_max_results.CostAllocationTagsMaxResults"
    ]
    """<p>The maximum number of objects that are returned for this request. By default, the request returns 100 results. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListCostAllocationTagsRequest) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_cost_explorer.types.cost_allocation_tag_status

        out["Status"] = (
            capo_cost_explorer.types.cost_allocation_tag_status._serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "tag_keys" in value:
        import capo_cost_explorer.types.cost_allocation_tag_key_list

        out["TagKeys"] = (
            capo_cost_explorer.types.cost_allocation_tag_key_list._serialize_aws_json_1_1(
                value["tag_keys"]
            )
        )
    if "type" in value:
        import capo_cost_explorer.types.cost_allocation_tag_type

        out["Type"] = (
            capo_cost_explorer.types.cost_allocation_tag_type._serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
