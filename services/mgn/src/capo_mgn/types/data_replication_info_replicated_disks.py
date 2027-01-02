"""Generated from Smithy shape ``com.amazonaws.mgn#DataReplicationInfoReplicatedDisks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.data_replication_info_replicated_disk

DataReplicationInfoReplicatedDisks: TypeAlias = list[
    "capo_mgn.types.data_replication_info_replicated_disk.DataReplicationInfoReplicatedDisk"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataReplicationInfoReplicatedDisks:
    import capo_mgn.types.data_replication_info_replicated_disk

    out: DataReplicationInfoReplicatedDisks = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.data_replication_info_replicated_disk._deserialize_json(item)
        )
    return out
