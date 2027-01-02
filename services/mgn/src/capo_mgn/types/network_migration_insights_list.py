"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationInsightsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_insight

NetworkMigrationInsightsList: TypeAlias = list[
    "capo_mgn.types.network_migration_insight.NetworkMigrationInsight"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationInsightsList:
    import capo_mgn.types.network_migration_insight

    out: NetworkMigrationInsightsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.network_migration_insight._deserialize_json(item))
    return out
