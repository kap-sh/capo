"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationCodeGenerationArtifacts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_code_generation_artifact

NetworkMigrationCodeGenerationArtifacts: TypeAlias = list[
    "capo_mgn.types.network_migration_code_generation_artifact.NetworkMigrationCodeGenerationArtifact"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationCodeGenerationArtifacts:
    import capo_mgn.types.network_migration_code_generation_artifact

    out: NetworkMigrationCodeGenerationArtifacts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_code_generation_artifact._deserialize_json(
                item
            )
        )
    return out
