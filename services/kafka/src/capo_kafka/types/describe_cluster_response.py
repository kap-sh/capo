"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeClusterResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.cluster_info


class DescribeClusterResponse(TypedDict, closed=True):
    cluster_info: NotRequired["capo_kafka.types.cluster_info.ClusterInfo"]
    """<p>The cluster information.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeClusterResponse:
    out: DescribeClusterResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterInfo") is not None:
        import capo_kafka.types.cluster_info

        out["cluster_info"] = capo_kafka.types.cluster_info._deserialize_json(
            data["clusterInfo"]
        )
    return out
