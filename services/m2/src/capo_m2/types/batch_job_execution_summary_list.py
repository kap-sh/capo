"""Generated from Smithy shape ``com.amazonaws.m2#BatchJobExecutionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.batch_job_execution_summary

BatchJobExecutionSummaryList: TypeAlias = list[
    "capo_m2.types.batch_job_execution_summary.BatchJobExecutionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchJobExecutionSummaryList:
    import capo_m2.types.batch_job_execution_summary

    out: BatchJobExecutionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.batch_job_execution_summary._deserialize_json(item))
    return out
