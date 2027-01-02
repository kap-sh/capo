"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ListQueuesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer
    import capo_mediaconvert.types.__list_of_queue
    import capo_mediaconvert.types.__string


class ListQueuesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Use this string to request the next batch of queues."""
    queues: NotRequired["capo_mediaconvert.types.__list_of_queue.__listOfQueue"]
    """List of queues."""
    total_concurrent_jobs: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The maximum number of jobs that MediaConvert can process at one time, across all of your on-demand queues in the current AWS Region."""
    unallocated_concurrent_jobs: NotRequired[
        "capo_mediaconvert.types.__integer.__integer"
    ]
    """The remaining number of concurrent jobs that are not associated with a queue and are available to allocate to a queue. You can allocate these jobs when you create or update a queue."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListQueuesResponse:
    out: ListQueuesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("queues") is not None:
        import capo_mediaconvert.types.__list_of_queue

        out["queues"] = capo_mediaconvert.types.__list_of_queue._deserialize_json(
            data["queues"]
        )
    if data.get("totalConcurrentJobs") is not None:
        out["total_concurrent_jobs"] = data["totalConcurrentJobs"]
    if data.get("unallocatedConcurrentJobs") is not None:
        out["unallocated_concurrent_jobs"] = data["unallocatedConcurrentJobs"]
    return out
