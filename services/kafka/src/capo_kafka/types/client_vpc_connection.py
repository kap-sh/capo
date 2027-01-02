"""Generated from Smithy shape ``com.amazonaws.kafka#ClientVpcConnection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.vpc_connection_state


class ClientVpcConnection(TypedDict, closed=True):
    authentication: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Information about the auth scheme of Vpc Connection.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>Creation time of the Vpc Connection.</p>"""
    state: NotRequired["capo_kafka.types.vpc_connection_state.VpcConnectionState"]
    """<p>State of the Vpc Connection.</p>"""
    vpc_connection_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The ARN that identifies the Vpc Connection.</p>"""
    owner: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Owner of the Vpc Connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClientVpcConnection:
    out: ClientVpcConnection = {}  # type: ignore[typeddict-item]
    if data.get("authentication") is not None:
        out["authentication"] = data["authentication"]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("state") is not None:
        import capo_kafka.types.vpc_connection_state

        out["state"] = capo_kafka.types.vpc_connection_state._deserialize_json(
            data["state"]
        )
    if data.get("vpcConnectionArn") is not None:
        out["vpc_connection_arn"] = data["vpcConnectionArn"]
    if data.get("owner") is not None:
        out["owner"] = data["owner"]
    return out
