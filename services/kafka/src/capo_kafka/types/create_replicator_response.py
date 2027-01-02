"""Generated from Smithy shape ``com.amazonaws.kafka#CreateReplicatorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.replicator_state


class CreateReplicatorResponse(TypedDict, closed=True):
    replicator_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the replicator.</p>"""
    replicator_name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Name of the replicator provided by the customer.</p>"""
    replicator_state: NotRequired["capo_kafka.types.replicator_state.ReplicatorState"]
    """<p>State of the replicator.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateReplicatorResponse:
    out: CreateReplicatorResponse = {}  # type: ignore[typeddict-item]
    if data.get("replicatorArn") is not None:
        out["replicator_arn"] = data["replicatorArn"]
    if data.get("replicatorName") is not None:
        out["replicator_name"] = data["replicatorName"]
    if data.get("replicatorState") is not None:
        import capo_kafka.types.replicator_state

        out["replicator_state"] = capo_kafka.types.replicator_state._deserialize_json(
            data["replicatorState"]
        )
    return out
