"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfileManualAssignmentQueueConfigSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.routing_profile_manual_assignment_queue_config_summary

RoutingProfileManualAssignmentQueueConfigSummaryList: TypeAlias = list[
    "capo_connect.types.routing_profile_manual_assignment_queue_config_summary.RoutingProfileManualAssignmentQueueConfigSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(
    data: list,
) -> RoutingProfileManualAssignmentQueueConfigSummaryList:
    import capo_connect.types.routing_profile_manual_assignment_queue_config_summary

    out: RoutingProfileManualAssignmentQueueConfigSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.routing_profile_manual_assignment_queue_config_summary._deserialize_json(
                item
            )
        )
    return out
