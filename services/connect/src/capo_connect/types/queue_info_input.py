"""Generated from Smithy shape ``com.amazonaws.connect#QueueInfoInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.queue_id


class QueueInfoInput(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.queue_id.QueueId"]
    """<p>The identifier of the queue.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QueueInfoInput) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    return out
