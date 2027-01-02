"""Generated from Smithy shape ``com.amazonaws.glue#GetJobRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.generic_string
    import capo_glue.types.job_run_list


class GetJobRunsResponse(TypedDict, closed=True):
    job_runs: NotRequired["capo_glue.types.job_run_list.JobRunList"]
    """<p>A list of job-run metadata objects.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if not all requested job runs have been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetJobRunsResponse:
    out: GetJobRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobRuns") is not None:
        import capo_glue.types.job_run_list

        out["job_runs"] = capo_glue.types.job_run_list._deserialize_aws_json_1_1(
            data["JobRuns"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
