"""Generated from Smithy shape ``com.amazonaws.batch#JobQueueDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.job_queue_detail

JobQueueDetailList: TypeAlias = list["capo_batch.types.job_queue_detail.JobQueueDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobQueueDetailList:
    import capo_batch.types.job_queue_detail

    out: JobQueueDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.job_queue_detail._deserialize_json(item))
    return out
