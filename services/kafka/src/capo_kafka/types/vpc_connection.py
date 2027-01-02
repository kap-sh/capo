"""Generated from Smithy shape ``com.amazonaws.kafka#VpcConnection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.vpc_connection_state


class VpcConnection(TypedDict, closed=True):
    vpc_connection_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The ARN that identifies the Vpc Connection.</p>"""
    target_cluster_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The ARN that identifies the Cluster which the Vpc Connection belongs to.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>Creation time of the Vpc Connection.</p>"""
    authentication: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Information about the auth scheme of Vpc Connection.</p>"""
    vpc_id: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The vpcId that belongs to the Vpc Connection.</p>"""
    state: NotRequired["capo_kafka.types.vpc_connection_state.VpcConnectionState"]
    """<p>State of the Vpc Connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcConnection:
    out: VpcConnection = {}  # type: ignore[typeddict-item]
    if data.get("vpcConnectionArn") is not None:
        out["vpc_connection_arn"] = data["vpcConnectionArn"]
    if data.get("targetClusterArn") is not None:
        out["target_cluster_arn"] = data["targetClusterArn"]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("authentication") is not None:
        out["authentication"] = data["authentication"]
    if data.get("vpcId") is not None:
        out["vpc_id"] = data["vpcId"]
    if data.get("state") is not None:
        import capo_kafka.types.vpc_connection_state

        out["state"] = capo_kafka.types.vpc_connection_state._deserialize_json(
            data["state"]
        )
    return out
