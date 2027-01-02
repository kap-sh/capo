"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfileManualAssignmentQueueConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.routing_profile_manual_assignment_queue_config

RoutingProfileManualAssignmentQueueConfigList: TypeAlias = list[
    "capo_connect.types.routing_profile_manual_assignment_queue_config.RoutingProfileManualAssignmentQueueConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingProfileManualAssignmentQueueConfigList) -> list:
    import capo_connect.types.routing_profile_manual_assignment_queue_config

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.routing_profile_manual_assignment_queue_config._serialize_json(
                item
            )
        )
    return out
