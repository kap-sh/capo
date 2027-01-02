"""Generated from Smithy shape ``com.amazonaws.opensearch#ListInstanceTypeDetailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.instance_type_details_list
    import capo_opensearch.types.next_token


class ListInstanceTypeDetailsResponse(TypedDict, closed=True):
    instance_type_details: NotRequired[
        "capo_opensearch.types.instance_type_details_list.InstanceTypeDetailsList"
    ]
    """<p>Lists all supported instance types and features for the given OpenSearch or Elasticsearch version.</p>"""
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInstanceTypeDetailsResponse:
    out: ListInstanceTypeDetailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("InstanceTypeDetails") is not None:
        import capo_opensearch.types.instance_type_details_list

        out["instance_type_details"] = (
            capo_opensearch.types.instance_type_details_list._deserialize_json(
                data["InstanceTypeDetails"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
