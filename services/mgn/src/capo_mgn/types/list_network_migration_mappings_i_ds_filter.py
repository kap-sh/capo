"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationMappingsIDsFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_job_id

ListNetworkMigrationMappingsIDsFilter: TypeAlias = list[
    "capo_mgn.types.network_migration_job_id.NetworkMigrationJobID"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListNetworkMigrationMappingsIDsFilter) -> list:
    return list(value)
