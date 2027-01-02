"""Generated from Smithy shape ``com.amazonaws.kafka#ClusterOperationV2Summary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.cluster_type


class ClusterOperationV2Summary(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>ARN of the cluster.</p>"""
    cluster_type: NotRequired["capo_kafka.types.cluster_type.ClusterType"]
    """<p>Type of the backend cluster.</p>"""
    start_time: NotRequired["capo_kafka.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The time at which operation was started.</p>"""
    end_time: NotRequired["capo_kafka.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The time at which the operation finished.</p>"""
    operation_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>ARN of the cluster operation.</p>"""
    operation_state: NotRequired["capo_kafka.types.__string.__string"]
    """<p>State of the cluster operation.</p>"""
    operation_type: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Type of the cluster operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClusterOperationV2Summary:
    out: ClusterOperationV2Summary = {}  # type: ignore[typeddict-item]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("clusterType") is not None:
        import capo_kafka.types.cluster_type

        out["cluster_type"] = capo_kafka.types.cluster_type._deserialize_json(
            data["clusterType"]
        )
    if data.get("startTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["start_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["end_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["endTime"]
        )
    if data.get("operationArn") is not None:
        out["operation_arn"] = data["operationArn"]
    if data.get("operationState") is not None:
        out["operation_state"] = data["operationState"]
    if data.get("operationType") is not None:
        out["operation_type"] = data["operationType"]
    return out
