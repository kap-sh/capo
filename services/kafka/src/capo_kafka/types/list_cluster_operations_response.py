"""Generated from Smithy shape ``com.amazonaws.kafka#ListClusterOperationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_cluster_operation_info
    import capo_kafka.types.__string


class ListClusterOperationsResponse(TypedDict, closed=True):
    cluster_operation_info_list: NotRequired[
        "capo_kafka.types.__list_of_cluster_operation_info.__listOfClusterOperationInfo"
    ]
    """<p>An array of cluster operation information objects.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>If the response of ListClusterOperations is truncated, it returns a NextToken in the response. This Nexttoken should be sent in the subsequent request to ListClusterOperations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListClusterOperationsResponse:
    out: ListClusterOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterOperationInfoList") is not None:
        import capo_kafka.types.__list_of_cluster_operation_info

        out["cluster_operation_info_list"] = (
            capo_kafka.types.__list_of_cluster_operation_info._deserialize_json(
                data["clusterOperationInfoList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
