"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#DbBackupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.db_backup_summary

DbBackupSummaryList: TypeAlias = list[
    "capo_timestream_influxdb.types.db_backup_summary.DbBackupSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DbBackupSummaryList:
    import capo_timestream_influxdb.types.db_backup_summary

    out: DbBackupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_influxdb.types.db_backup_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
