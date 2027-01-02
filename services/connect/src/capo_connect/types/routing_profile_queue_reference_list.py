"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfileQueueReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.routing_profile_queue_reference

RoutingProfileQueueReferenceList: TypeAlias = list[
    "capo_connect.types.routing_profile_queue_reference.RoutingProfileQueueReference"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingProfileQueueReferenceList) -> list:
    import capo_connect.types.routing_profile_queue_reference

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.routing_profile_queue_reference._serialize_json(item)
        )
    return out
