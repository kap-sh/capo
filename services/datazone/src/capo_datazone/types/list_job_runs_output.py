"""Generated from Smithy shape ``com.amazonaws.datazone#ListJobRunsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.job_run_summaries
    import capo_datazone.types.pagination_token


class ListJobRunsOutput(TypedDict, closed=True):
    items: NotRequired["capo_datazone.types.job_run_summaries.JobRunSummaries"]
    """<p>The results of the ListJobRuns action.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of job runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of job runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListJobRuns to list the next set of job runs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListJobRunsOutput:
    out: ListJobRunsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_datazone.types.job_run_summaries

        out["items"] = capo_datazone.types.job_run_summaries._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
