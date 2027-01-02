"""Generated from Smithy shape ``com.amazonaws.drs#ReplicationConfigurationReplicatedDisks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.replication_configuration_replicated_disk

ReplicationConfigurationReplicatedDisks: TypeAlias = list[
    "capo_drs.types.replication_configuration_replicated_disk.ReplicationConfigurationReplicatedDisk"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReplicationConfigurationReplicatedDisks) -> list:
    import capo_drs.types.replication_configuration_replicated_disk

    out: list = []
    for item in value:
        out.append(
            capo_drs.types.replication_configuration_replicated_disk._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> ReplicationConfigurationReplicatedDisks:
    import capo_drs.types.replication_configuration_replicated_disk

    out: ReplicationConfigurationReplicatedDisks = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_drs.types.replication_configuration_replicated_disk._deserialize_json(
                item
            )
        )
    return out
