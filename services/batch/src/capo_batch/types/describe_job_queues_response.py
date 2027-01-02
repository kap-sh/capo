"""Generated from Smithy shape ``com.amazonaws.batch#DescribeJobQueuesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.job_queue_detail_list
    import capo_batch.types.string


class DescribeJobQueuesResponse(TypedDict, closed=True):
    job_queues: NotRequired["capo_batch.types.job_queue_detail_list.JobQueueDetailList"]
    """<p>The list of job queues.</p>"""
    next_token: NotRequired["capo_batch.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribeJobQueues</code> request. When the results of a <code>DescribeJobQueues</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeJobQueuesResponse:
    out: DescribeJobQueuesResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobQueues") is not None:
        import capo_batch.types.job_queue_detail_list

        out["job_queues"] = capo_batch.types.job_queue_detail_list._deserialize_json(
            data["jobQueues"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
