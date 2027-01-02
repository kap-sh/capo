"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationMapperSegmentsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_mapper_segment

NetworkMigrationMapperSegmentsList: TypeAlias = list[
    "capo_mgn.types.network_migration_mapper_segment.NetworkMigrationMapperSegment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationMapperSegmentsList:
    import capo_mgn.types.network_migration_mapper_segment

    out: NetworkMigrationMapperSegmentsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_mapper_segment._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: NetworkMigrationMapperSegmentsList) -> list[Any]:
    import capo_mgn.types.network_migration_mapper_segment

    return [
        capo_mgn.types.network_migration_mapper_segment._redact_sensitive(item)
        for item in value
    ]
