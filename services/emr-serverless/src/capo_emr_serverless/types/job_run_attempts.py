"""Generated from Smithy shape ``com.amazonaws.emrserverless#JobRunAttempts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.job_run_attempt_summary

JobRunAttempts: TypeAlias = list[
    "capo_emr_serverless.types.job_run_attempt_summary.JobRunAttemptSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobRunAttempts:
    import capo_emr_serverless.types.job_run_attempt_summary

    out: JobRunAttempts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr_serverless.types.job_run_attempt_summary._deserialize_json(item)
        )
    return out
