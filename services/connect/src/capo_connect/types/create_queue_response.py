"""Generated from Smithy shape ``com.amazonaws.connect#CreateQueueResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.queue_id


class CreateQueueResponse(TypedDict, closed=True):
    queue_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the queue.</p>"""
    queue_id: NotRequired["capo_connect.types.queue_id.QueueId"]
    """<p>The identifier for the queue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateQueueResponse:
    out: CreateQueueResponse = {}  # type: ignore[typeddict-item]
    if data.get("QueueArn") is not None:
        out["queue_arn"] = data["QueueArn"]
    if data.get("QueueId") is not None:
        out["queue_id"] = data["QueueId"]
    return out
