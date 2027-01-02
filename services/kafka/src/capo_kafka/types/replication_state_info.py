"""Generated from Smithy shape ``com.amazonaws.kafka#ReplicationStateInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class ReplicationStateInfo(TypedDict, closed=True):
    code: NotRequired["capo_kafka.types.__string.__string"]
    """Code that describes the current state of the replicator."""
    message: NotRequired["capo_kafka.types.__string.__string"]
    """Message that describes the state of the replicator."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReplicationStateInfo:
    out: ReplicationStateInfo = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
