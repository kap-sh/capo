"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationMappingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_mapping_job_details

NetworkMigrationMappingsList: TypeAlias = list[
    "capo_mgn.types.network_migration_mapping_job_details.NetworkMigrationMappingJobDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationMappingsList:
    import capo_mgn.types.network_migration_mapping_job_details

    out: NetworkMigrationMappingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_mapping_job_details._deserialize_json(item)
        )
    return out
