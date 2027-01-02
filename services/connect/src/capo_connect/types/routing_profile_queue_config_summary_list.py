"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfileQueueConfigSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.routing_profile_queue_config_summary

RoutingProfileQueueConfigSummaryList: TypeAlias = list[
    "capo_connect.types.routing_profile_queue_config_summary.RoutingProfileQueueConfigSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoutingProfileQueueConfigSummaryList:
    import capo_connect.types.routing_profile_queue_config_summary

    out: RoutingProfileQueueConfigSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.routing_profile_queue_config_summary._deserialize_json(
                item
            )
        )
    return out
