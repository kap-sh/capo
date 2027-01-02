"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeClusterOperationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.cluster_operation_info


class DescribeClusterOperationResponse(TypedDict, closed=True):
    cluster_operation_info: NotRequired[
        "capo_kafka.types.cluster_operation_info.ClusterOperationInfo"
    ]
    """<p>Cluster operation information</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeClusterOperationResponse:
    out: DescribeClusterOperationResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterOperationInfo") is not None:
        import capo_kafka.types.cluster_operation_info

        out["cluster_operation_info"] = (
            capo_kafka.types.cluster_operation_info._deserialize_json(
                data["clusterOperationInfo"]
            )
        )
    return out
