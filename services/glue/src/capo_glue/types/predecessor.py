"""Generated from Smithy shape ``com.amazonaws.glue#Predecessor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.id_string
    import capo_glue.types.name_string


class Predecessor(TypedDict, closed=True):
    job_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the job definition used by the predecessor job run.</p>"""
    run_id: NotRequired["capo_glue.types.id_string.IdString"]
    """<p>The job-run ID of the predecessor job run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Predecessor:
    out: Predecessor = {}  # type: ignore[typeddict-item]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    return out
