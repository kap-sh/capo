"""Generated from Smithy shape ``com.amazonaws.quicksight#SnapshotJobResultFileGroupList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.snapshot_job_result_file_group

SnapshotJobResultFileGroupList: TypeAlias = list[
    "capo_quicksight.types.snapshot_job_result_file_group.SnapshotJobResultFileGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SnapshotJobResultFileGroupList:
    import capo_quicksight.types.snapshot_job_result_file_group

    out: SnapshotJobResultFileGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.snapshot_job_result_file_group._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: SnapshotJobResultFileGroupList) -> list[Any]:
    import capo_quicksight.types.snapshot_job_result_file_group

    return [
        capo_quicksight.types.snapshot_job_result_file_group._redact_sensitive(item)
        for item in value
    ]
