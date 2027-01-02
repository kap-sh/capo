"""Generated from Smithy shape ``com.amazonaws.efs#ReplicationConfigurationDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_efs.types.replication_configuration_description

ReplicationConfigurationDescriptions: TypeAlias = list[
    "capo_efs.types.replication_configuration_description.ReplicationConfigurationDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReplicationConfigurationDescriptions:
    import capo_efs.types.replication_configuration_description

    out: ReplicationConfigurationDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_efs.types.replication_configuration_description._deserialize_json(item)
        )
    return out
