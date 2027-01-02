"""Generated from Smithy shape ``com.amazonaws.kendra#SnapshotsDataRecords``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.snapshots_data_record

SnapshotsDataRecords: TypeAlias = list[
    "capo_kendra.types.snapshots_data_record.SnapshotsDataRecord"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SnapshotsDataRecords:
    import capo_kendra.types.snapshots_data_record

    out: SnapshotsDataRecords = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.snapshots_data_record._deserialize_aws_json_1_1(item)
        )
    return out
