"""Generated from Smithy shape ``com.amazonaws.personalize#ListBatchSegmentJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.batch_segment_jobs
    import capo_personalize.types.next_token


class ListBatchSegmentJobsResponse(TypedDict, closed=True):
    batch_segment_jobs: NotRequired[
        "capo_personalize.types.batch_segment_jobs.BatchSegmentJobs"
    ]
    """<p>A list containing information on each job that is returned.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. The value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListBatchSegmentJobsResponse:
    out: ListBatchSegmentJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("batchSegmentJobs") is not None:
        import capo_personalize.types.batch_segment_jobs

        out["batch_segment_jobs"] = (
            capo_personalize.types.batch_segment_jobs._deserialize_aws_json_1_1(
                data["batchSegmentJobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
