"""Generated from Smithy shape ``com.amazonaws.qbusiness#DataSourceSyncJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.data_source_sync_job

DataSourceSyncJobs: TypeAlias = list[
    "capo_qbusiness.types.data_source_sync_job.DataSourceSyncJob"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataSourceSyncJobs:
    import capo_qbusiness.types.data_source_sync_job

    out: DataSourceSyncJobs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.data_source_sync_job._deserialize_json(item))
    return out
