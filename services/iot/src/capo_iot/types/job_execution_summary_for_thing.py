"""Generated from Smithy shape ``com.amazonaws.iot#JobExecutionSummaryForThing``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_execution_summary
    import capo_iot.types.job_id


class JobExecutionSummaryForThing(TypedDict, closed=True):
    job_id: NotRequired["capo_iot.types.job_id.JobId"]
    """<p>The unique identifier you assigned to this job when it was created.</p>"""
    job_execution_summary: NotRequired[
        "capo_iot.types.job_execution_summary.JobExecutionSummary"
    ]
    """<p>Contains a subset of information about a job execution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobExecutionSummaryForThing:
    out: JobExecutionSummaryForThing = {}  # type: ignore[typeddict-item]
    if data.get("jobId") is not None:
        out["job_id"] = data["jobId"]
    if data.get("jobExecutionSummary") is not None:
        import capo_iot.types.job_execution_summary

        out["job_execution_summary"] = (
            capo_iot.types.job_execution_summary._deserialize_json(
                data["jobExecutionSummary"]
            )
        )
    return out
