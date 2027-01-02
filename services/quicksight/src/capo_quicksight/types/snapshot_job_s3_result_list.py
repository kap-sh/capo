"""Generated from Smithy shape ``com.amazonaws.quicksight#SnapshotJobS3ResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.snapshot_job_s3_result

SnapshotJobS3ResultList: TypeAlias = list[
    "capo_quicksight.types.snapshot_job_s3_result.SnapshotJobS3Result"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SnapshotJobS3ResultList:
    import capo_quicksight.types.snapshot_job_s3_result

    out: SnapshotJobS3ResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.snapshot_job_s3_result._deserialize_json(item))
    return out


def _redact_sensitive(value: SnapshotJobS3ResultList) -> list[Any]:
    import capo_quicksight.types.snapshot_job_s3_result

    return [
        capo_quicksight.types.snapshot_job_s3_result._redact_sensitive(item)
        for item in value
    ]
