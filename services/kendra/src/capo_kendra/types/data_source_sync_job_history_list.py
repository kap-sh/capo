"""Generated from Smithy shape ``com.amazonaws.kendra#DataSourceSyncJobHistoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.data_source_sync_job

DataSourceSyncJobHistoryList: TypeAlias = list[
    "capo_kendra.types.data_source_sync_job.DataSourceSyncJob"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataSourceSyncJobHistoryList:
    import capo_kendra.types.data_source_sync_job

    out: DataSourceSyncJobHistoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.data_source_sync_job._deserialize_aws_json_1_1(item)
        )
    return out
