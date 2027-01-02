"""Generated from Smithy shape ``com.amazonaws.ssm#ListInventoryEntriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.instance_id
    import capo_ssm.types.inventory_filter_list
    import capo_ssm.types.inventory_item_type_name
    import capo_ssm.types.max_results
    import capo_ssm.types.next_token


class ListInventoryEntriesRequest(TypedDict, closed=True):
    instance_id: "capo_ssm.types.instance_id.InstanceId"
    """<p>The managed node ID for which you want inventory information.</p>"""
    type_name: "capo_ssm.types.inventory_item_type_name.InventoryItemTypeName"
    """<p>The type of inventory item for which you want information.</p>"""
    filters: NotRequired["capo_ssm.types.inventory_filter_list.InventoryFilterList"]
    """<p>One or more filters. Use a filter to return a more specific list of results.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    max_results: NotRequired["capo_ssm.types.max_results.MaxResults"]
    """<p>The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListInventoryEntriesRequest) -> dict:
    out: dict = {}
    out["InstanceId"] = value["instance_id"]
    out["TypeName"] = value["type_name"]
    if "filters" in value:
        import capo_ssm.types.inventory_filter_list

        out["Filters"] = capo_ssm.types.inventory_filter_list._serialize_aws_json_1_1(
            value["filters"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
