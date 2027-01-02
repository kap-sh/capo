"""Generated from Smithy shape ``com.amazonaws.glue#FindMatchesTaskRunProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string
    import capo_glue.types.name_string


class FindMatchesTaskRunProperties(TypedDict, closed=True):
    job_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The job ID for the Find Matches task run.</p>"""
    job_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name assigned to the job for the Find Matches task run.</p>"""
    job_run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The job run ID for the Find Matches task run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FindMatchesTaskRunProperties:
    out: FindMatchesTaskRunProperties = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("JobRunId") is not None:
        out["job_run_id"] = data["JobRunId"]
    return out
