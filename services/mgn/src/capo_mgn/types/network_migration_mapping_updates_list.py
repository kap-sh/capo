"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationMappingUpdatesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_mapping_update_job_details

NetworkMigrationMappingUpdatesList: TypeAlias = list[
    "capo_mgn.types.network_migration_mapping_update_job_details.NetworkMigrationMappingUpdateJobDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationMappingUpdatesList:
    import capo_mgn.types.network_migration_mapping_update_job_details

    out: NetworkMigrationMappingUpdatesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_mapping_update_job_details._deserialize_json(
                item
            )
        )
    return out
