"""Generated from Smithy shape ``com.amazonaws.iot#JobExecutionSummaryForJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_execution_summary
    import capo_iot.types.thing_arn


class JobExecutionSummaryForJob(TypedDict, closed=True):
    thing_arn: NotRequired["capo_iot.types.thing_arn.ThingArn"]
    """<p>The ARN of the thing on which the job execution is running.</p>"""
    job_execution_summary: NotRequired[
        "capo_iot.types.job_execution_summary.JobExecutionSummary"
    ]
    """<p>Contains a subset of information about a job execution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobExecutionSummaryForJob:
    out: JobExecutionSummaryForJob = {}  # type: ignore[typeddict-item]
    if data.get("thingArn") is not None:
        out["thing_arn"] = data["thingArn"]
    if data.get("jobExecutionSummary") is not None:
        import capo_iot.types.job_execution_summary

        out["job_execution_summary"] = (
            capo_iot.types.job_execution_summary._deserialize_json(
                data["jobExecutionSummary"]
            )
        )
    return out
