"""Generated from Smithy shape ``com.amazonaws.kafka#ListNodesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_node_info
    import capo_kafka.types.__string


class ListNodesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The paginated results marker. When the result of a ListNodes operation is truncated, the call returns NextToken in the response. To get another batch of nodes, provide this token in your next request.</p>"""
    node_info_list: NotRequired["capo_kafka.types.__list_of_node_info.__listOfNodeInfo"]
    """<p>List containing a NodeInfo object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNodesResponse:
    out: ListNodesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("nodeInfoList") is not None:
        import capo_kafka.types.__list_of_node_info

        out["node_info_list"] = capo_kafka.types.__list_of_node_info._deserialize_json(
            data["nodeInfoList"]
        )
    return out
