"""Generated from Smithy shape ``com.amazonaws.mgn#ReplicationTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.replication_type

ReplicationTypes: TypeAlias = list["capo_mgn.types.replication_type.ReplicationType"]


# --- restJson1 ser/de ---
def _serialize_json(value: ReplicationTypes) -> list:
    return list(value)
