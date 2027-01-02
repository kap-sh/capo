"""Generated from Smithy shape ``com.amazonaws.firehose#DatabaseSnapshotInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.database_snapshot_info

DatabaseSnapshotInfoList: TypeAlias = list[
    "capo_firehose.types.database_snapshot_info.DatabaseSnapshotInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DatabaseSnapshotInfoList:
    import capo_firehose.types.database_snapshot_info

    out: DatabaseSnapshotInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_firehose.types.database_snapshot_info._deserialize_aws_json_1_1(item)
        )
    return out
