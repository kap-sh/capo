"""Generated from Smithy shape ``com.amazonaws.connect#ContactSearchSummaryQueueInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.queue_id
    import capo_connect.types.timestamp


class ContactSearchSummaryQueueInfo(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.queue_id.QueueId"]
    """<p>The unique identifier for the queue.</p>"""
    enqueue_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the contact was added to the queue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactSearchSummaryQueueInfo:
    out: ContactSearchSummaryQueueInfo = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("EnqueueTimestamp") is not None:
        import capo_connect.types.timestamp

        out["enqueue_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["EnqueueTimestamp"]
        )
    return out
