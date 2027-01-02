"""Generated from Smithy shape ``com.amazonaws.mgn#StartNetworkMigrationMappingUpdateSegments``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.start_network_migration_mapping_update_segment

StartNetworkMigrationMappingUpdateSegments: TypeAlias = list[
    "capo_mgn.types.start_network_migration_mapping_update_segment.StartNetworkMigrationMappingUpdateSegment"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StartNetworkMigrationMappingUpdateSegments) -> list:
    import capo_mgn.types.start_network_migration_mapping_update_segment

    out: list = []
    for item in value:
        out.append(
            capo_mgn.types.start_network_migration_mapping_update_segment._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: StartNetworkMigrationMappingUpdateSegments) -> list[Any]:
    import capo_mgn.types.start_network_migration_mapping_update_segment

    return [
        capo_mgn.types.start_network_migration_mapping_update_segment._redact_sensitive(
            item
        )
        for item in value
    ]
