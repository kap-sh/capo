"""Generated from Smithy shape ``com.amazonaws.batch#TerminateServiceJobsErrorDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.terminate_service_jobs_error_detail

TerminateServiceJobsErrorDetailList: TypeAlias = list[
    "capo_batch.types.terminate_service_jobs_error_detail.TerminateServiceJobsErrorDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TerminateServiceJobsErrorDetailList:
    import capo_batch.types.terminate_service_jobs_error_detail

    out: TerminateServiceJobsErrorDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.terminate_service_jobs_error_detail._deserialize_json(item)
        )
    return out
