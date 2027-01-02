"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribeReservedInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.reserved_instance_list
    import capo_opensearch.types.string


class DescribeReservedInstancesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_opensearch.types.string.String"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page.</p>"""
    reserved_instances: NotRequired[
        "capo_opensearch.types.reserved_instance_list.ReservedInstanceList"
    ]
    """<p>List of Reserved Instances in the current Region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeReservedInstancesResponse:
    out: DescribeReservedInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ReservedInstances") is not None:
        import capo_opensearch.types.reserved_instance_list

        out["reserved_instances"] = (
            capo_opensearch.types.reserved_instance_list._deserialize_json(
                data["ReservedInstances"]
            )
        )
    return out
