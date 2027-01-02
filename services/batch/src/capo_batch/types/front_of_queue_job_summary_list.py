"""Generated from Smithy shape ``com.amazonaws.batch#FrontOfQueueJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.front_of_queue_job_summary

FrontOfQueueJobSummaryList: TypeAlias = list[
    "capo_batch.types.front_of_queue_job_summary.FrontOfQueueJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FrontOfQueueJobSummaryList:
    import capo_batch.types.front_of_queue_job_summary

    out: FrontOfQueueJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.front_of_queue_job_summary._deserialize_json(item))
    return out
