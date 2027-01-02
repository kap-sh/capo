"""Generated from Smithy shape ``com.amazonaws.kafka#UpdateClusterKafkaVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class UpdateClusterKafkaVersionResponse(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    cluster_operation_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the cluster operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateClusterKafkaVersionResponse:
    out: UpdateClusterKafkaVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("clusterOperationArn") is not None:
        out["cluster_operation_arn"] = data["clusterOperationArn"]
    return out
