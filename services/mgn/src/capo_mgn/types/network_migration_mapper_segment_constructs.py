"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationMapperSegmentConstructs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_mapper_segment_construct

NetworkMigrationMapperSegmentConstructs: TypeAlias = list[
    "capo_mgn.types.network_migration_mapper_segment_construct.NetworkMigrationMapperSegmentConstruct"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationMapperSegmentConstructs:
    import capo_mgn.types.network_migration_mapper_segment_construct

    out: NetworkMigrationMapperSegmentConstructs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_mapper_segment_construct._deserialize_json(
                item
            )
        )
    return out
