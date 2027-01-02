"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationCodeGenerationSegmentsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_code_generation_segment

NetworkMigrationCodeGenerationSegmentsList: TypeAlias = list[
    "capo_mgn.types.network_migration_code_generation_segment.NetworkMigrationCodeGenerationSegment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationCodeGenerationSegmentsList:
    import capo_mgn.types.network_migration_code_generation_segment

    out: NetworkMigrationCodeGenerationSegmentsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_code_generation_segment._deserialize_json(
                item
            )
        )
    return out
