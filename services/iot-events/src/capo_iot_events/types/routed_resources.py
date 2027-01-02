"""Generated from Smithy shape ``com.amazonaws.iotevents#RoutedResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.routed_resource

RoutedResources: TypeAlias = list[
    "capo_iot_events.types.routed_resource.RoutedResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoutedResources:
    import capo_iot_events.types.routed_resource

    out: RoutedResources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.routed_resource._deserialize_json(item))
    return out
