"""Generated from Smithy shape ``com.amazonaws.glue#GetJobRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.boolean_value
    import capo_glue.types.id_string
    import capo_glue.types.name_string


class GetJobRunRequest(TypedDict, closed=True):
    job_name: "capo_glue.types.name_string.NameString"
    """<p>Name of the job definition being run.</p>"""
    run_id: "capo_glue.types.id_string.IdString"
    """<p>The ID of the job run.</p>"""
    predecessors_included: NotRequired["capo_glue.types.boolean_value.BooleanValue"]
    """<p>True if a list of predecessor runs should be returned.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetJobRunRequest) -> dict:
    out: dict = {}
    out["JobName"] = value["job_name"]
    out["RunId"] = value["run_id"]
    if "predecessors_included" in value:
        out["PredecessorsIncluded"] = value["predecessors_included"]
    return out
