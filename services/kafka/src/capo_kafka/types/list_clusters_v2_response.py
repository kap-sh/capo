"""Generated from Smithy shape ``com.amazonaws.kafka#ListClustersV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_cluster
    import capo_kafka.types.__string


class ListClustersV2Response(TypedDict, closed=True):
    cluster_info_list: NotRequired["capo_kafka.types.__list_of_cluster.__listOfCluster"]
    """<p>Information on each of the MSK clusters in the response.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The paginated results marker. When the result of a ListClusters operation is truncated, the call returns NextToken in the response. To get another batch of clusters, provide this token in your next request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListClustersV2Response:
    out: ListClustersV2Response = {}  # type: ignore[typeddict-item]
    if data.get("clusterInfoList") is not None:
        import capo_kafka.types.__list_of_cluster

        out["cluster_info_list"] = capo_kafka.types.__list_of_cluster._deserialize_json(
            data["clusterInfoList"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
