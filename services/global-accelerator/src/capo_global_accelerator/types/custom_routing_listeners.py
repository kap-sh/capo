"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CustomRoutingListeners``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_listener

CustomRoutingListeners: TypeAlias = list[
    "capo_global_accelerator.types.custom_routing_listener.CustomRoutingListener"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CustomRoutingListeners:
    import capo_global_accelerator.types.custom_routing_listener

    out: CustomRoutingListeners = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.custom_routing_listener._deserialize_aws_json_1_1(
                item
            )
        )
    return out
