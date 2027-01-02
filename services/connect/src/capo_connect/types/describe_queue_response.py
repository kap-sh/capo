"""Generated from Smithy shape ``com.amazonaws.connect#DescribeQueueResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.queue


class DescribeQueueResponse(TypedDict, closed=True):
    queue: NotRequired["capo_connect.types.queue.Queue"]
    """<p>The name of the queue.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeQueueResponse:
    out: DescribeQueueResponse = {}  # type: ignore[typeddict-item]
    if data.get("Queue") is not None:
        import capo_connect.types.queue

        out["queue"] = capo_connect.types.queue._deserialize_json(data["Queue"])
    return out
