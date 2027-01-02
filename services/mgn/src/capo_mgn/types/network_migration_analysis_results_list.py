"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationAnalysisResultsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_analysis_result

NetworkMigrationAnalysisResultsList: TypeAlias = list[
    "capo_mgn.types.network_migration_analysis_result.NetworkMigrationAnalysisResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationAnalysisResultsList:
    import capo_mgn.types.network_migration_analysis_result

    out: NetworkMigrationAnalysisResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_analysis_result._deserialize_json(item)
        )
    return out
