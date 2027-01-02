"""Generated from Smithy shape ``com.amazonaws.drs#ReplicationConfigurationTemplateIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.replication_configuration_template_id

ReplicationConfigurationTemplateIDs: TypeAlias = list[
    "capo_drs.types.replication_configuration_template_id.ReplicationConfigurationTemplateID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReplicationConfigurationTemplateIDs) -> list:
    return list(value)
