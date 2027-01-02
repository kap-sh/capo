"""Generated from Smithy shape ``com.amazonaws.glue#GetJobRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.job_run


class GetJobRunResponse(TypedDict, closed=True):
    job_run: NotRequired["capo_glue.types.job_run.JobRun"]
    """<p>The requested job-run metadata.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetJobRunResponse:
    out: GetJobRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobRun") is not None:
        import capo_glue.types.job_run

        out["job_run"] = capo_glue.types.job_run._deserialize_aws_json_1_1(
            data["JobRun"]
        )
    return out
