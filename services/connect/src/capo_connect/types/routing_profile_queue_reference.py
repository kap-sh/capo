"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfileQueueReference``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.channel
    import capo_connect.types.queue_id


class RoutingProfileQueueReference(TypedDict, closed=True):
    queue_id: "capo_connect.types.queue_id.QueueId"
    """<p>The identifier for the queue.</p>"""
    channel: "capo_connect.types.channel.Channel"
    """<p>The channels agents can handle in the Contact Control Panel (CCP) for this routing profile.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingProfileQueueReference) -> dict:
    out: dict = {}
    out["QueueId"] = value["queue_id"]
    import capo_connect.types.channel

    out["Channel"] = capo_connect.types.channel._serialize_json(value["channel"])
    return out
