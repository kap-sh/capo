"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationAnalysesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_analysis_job_details

NetworkMigrationAnalysesList: TypeAlias = list[
    "capo_mgn.types.network_migration_analysis_job_details.NetworkMigrationAnalysisJobDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationAnalysesList:
    import capo_mgn.types.network_migration_analysis_job_details

    out: NetworkMigrationAnalysesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_analysis_job_details._deserialize_json(
                item
            )
        )
    return out
