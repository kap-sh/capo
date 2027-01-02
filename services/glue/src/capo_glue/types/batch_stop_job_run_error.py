"""Generated from Smithy shape ``com.amazonaws.glue#BatchStopJobRunError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.error_detail
    import capo_glue.types.id_string
    import capo_glue.types.name_string


class BatchStopJobRunError(TypedDict, closed=True):
    job_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the job definition that is used in the job run in question.</p>"""
    job_run_id: NotRequired["capo_glue.types.id_string.IdString"]
    """<p>The <code>JobRunId</code> of the job run in question.</p>"""
    error_detail: NotRequired["capo_glue.types.error_detail.ErrorDetail"]
    """<p>Specifies details about the error that was encountered.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchStopJobRunError:
    out: BatchStopJobRunError = {}  # type: ignore[typeddict-item]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("JobRunId") is not None:
        out["job_run_id"] = data["JobRunId"]
    if data.get("ErrorDetail") is not None:
        import capo_glue.types.error_detail

        out["error_detail"] = capo_glue.types.error_detail._deserialize_aws_json_1_1(
            data["ErrorDetail"]
        )
    return out
