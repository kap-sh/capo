"""Generated from Smithy shape ``com.amazonaws.glue#JobBookmarkEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.integer_value
    import capo_glue.types.job_name
    import capo_glue.types.json_value
    import capo_glue.types.run_id


class JobBookmarkEntry(TypedDict, closed=True):
    job_name: NotRequired["capo_glue.types.job_name.JobName"]
    """<p>The name of the job in question.</p>"""
    version: "capo_glue.types.integer_value.IntegerValue"
    """<p>The version of the job.</p>"""
    run: "capo_glue.types.integer_value.IntegerValue"
    """<p>The run ID number.</p>"""
    attempt: "capo_glue.types.integer_value.IntegerValue"
    """<p>The attempt ID number.</p>"""
    previous_run_id: NotRequired["capo_glue.types.run_id.RunId"]
    """<p>The unique run identifier associated with the previous job run.</p>"""
    run_id: NotRequired["capo_glue.types.run_id.RunId"]
    """<p>The run ID number.</p>"""
    job_bookmark: NotRequired["capo_glue.types.json_value.JsonValue"]
    """<p>The bookmark itself.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> JobBookmarkEntry:
    out: JobBookmarkEntry = {}  # type: ignore[typeddict-item]
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    else:
        out["version"] = 0
    if data.get("Run") is not None:
        out["run"] = data["Run"]
    else:
        out["run"] = 0
    if data.get("Attempt") is not None:
        out["attempt"] = data["Attempt"]
    else:
        out["attempt"] = 0
    if data.get("PreviousRunId") is not None:
        out["previous_run_id"] = data["PreviousRunId"]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    if data.get("JobBookmark") is not None:
        out["job_bookmark"] = data["JobBookmark"]
    return out
