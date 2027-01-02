"""Generated from Smithy shape ``com.amazonaws.glue#BatchStopJobRunSuccessfulSubmission``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.id_string
    import capo_glue.types.name_string


class BatchStopJobRunSuccessfulSubmission(TypedDict, closed=True):
    job_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the job definition used in the job run that was stopped.</p>"""
    job_run_id: NotRequired["capo_glue.types.id_string.IdString"]
    """<p>The <code>JobRunId</code> of the job run that was stopped.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchStopJobRunSuccessfulSubmission:
    out: BatchStopJobRunSuccessfulSubmission = {}  # type: ignore[typeddict-item]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("JobRunId") is not None:
        out["job_run_id"] = data["JobRunId"]
    return out
