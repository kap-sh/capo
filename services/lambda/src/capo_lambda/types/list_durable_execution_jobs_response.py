"""Generated from Smithy shape ``com.amazonaws.lambda#ListDurableExecutionJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.durable_execution_job_list
    import capo_lambda.types.string


class ListDurableExecutionJobsResponse(TypedDict, closed=True):
    jobs: "capo_lambda.types.durable_execution_job_list.DurableExecutionJobList"
    """<p>A list of jobs.</p>"""
    next_marker: NotRequired["capo_lambda.types.string.String"]
    """<p>The pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDurableExecutionJobsResponse:
    out: ListDurableExecutionJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Jobs") is not None:
        import capo_lambda.types.durable_execution_job_list

        out["jobs"] = capo_lambda.types.durable_execution_job_list._deserialize_json(
            data["Jobs"]
        )
    else:
        out["jobs"] = []
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    return out
