"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfileManualAssignmentQueueConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.routing_profile_queue_reference


class RoutingProfileManualAssignmentQueueConfig(TypedDict, closed=True):
    queue_reference: "capo_connect.types.routing_profile_queue_reference.RoutingProfileQueueReference"


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingProfileManualAssignmentQueueConfig) -> dict:
    out: dict = {}
    import capo_connect.types.routing_profile_queue_reference

    out["QueueReference"] = (
        capo_connect.types.routing_profile_queue_reference._serialize_json(
            value["queue_reference"]
        )
    )
    return out
