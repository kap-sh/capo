"""Generated from Smithy shape ``com.amazonaws.batch#TerminateJobsErrorDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.terminate_jobs_error_detail

TerminateJobsErrorDetailList: TypeAlias = list[
    "capo_batch.types.terminate_jobs_error_detail.TerminateJobsErrorDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TerminateJobsErrorDetailList:
    import capo_batch.types.terminate_jobs_error_detail

    out: TerminateJobsErrorDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.terminate_jobs_error_detail._deserialize_json(item))
    return out
