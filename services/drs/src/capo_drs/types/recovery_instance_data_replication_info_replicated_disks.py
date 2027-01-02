"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryInstanceDataReplicationInfoReplicatedDisks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.recovery_instance_data_replication_info_replicated_disk

RecoveryInstanceDataReplicationInfoReplicatedDisks: TypeAlias = list[
    "capo_drs.types.recovery_instance_data_replication_info_replicated_disk.RecoveryInstanceDataReplicationInfoReplicatedDisk"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecoveryInstanceDataReplicationInfoReplicatedDisks:
    import capo_drs.types.recovery_instance_data_replication_info_replicated_disk

    out: RecoveryInstanceDataReplicationInfoReplicatedDisks = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_drs.types.recovery_instance_data_replication_info_replicated_disk._deserialize_json(
                item
            )
        )
    return out
