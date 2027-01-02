"""Generated from Smithy shape ``com.amazonaws.mediaconvert#UpdateQueueResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.queue


class UpdateQueueResponse(TypedDict, closed=True):
    queue: NotRequired["capo_mediaconvert.types.queue.Queue"]
    """You can use queues to manage the resources that are available to your AWS account for running multiple transcoding jobs at the same time. If you don't specify a queue, the service sends all jobs through the default queue. For more information, see https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-queues.html."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateQueueResponse:
    out: UpdateQueueResponse = {}  # type: ignore[typeddict-item]
    if data.get("queue") is not None:
        import capo_mediaconvert.types.queue

        out["queue"] = capo_mediaconvert.types.queue._deserialize_json(data["queue"])
    return out
