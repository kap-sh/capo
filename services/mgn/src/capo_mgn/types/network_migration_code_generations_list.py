"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationCodeGenerationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_code_generation_job_details

NetworkMigrationCodeGenerationsList: TypeAlias = list[
    "capo_mgn.types.network_migration_code_generation_job_details.NetworkMigrationCodeGenerationJobDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationCodeGenerationsList:
    import capo_mgn.types.network_migration_code_generation_job_details

    out: NetworkMigrationCodeGenerationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_code_generation_job_details._deserialize_json(
                item
            )
        )
    return out
