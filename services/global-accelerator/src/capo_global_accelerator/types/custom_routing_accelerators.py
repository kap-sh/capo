"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CustomRoutingAccelerators``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_accelerator

CustomRoutingAccelerators: TypeAlias = list[
    "capo_global_accelerator.types.custom_routing_accelerator.CustomRoutingAccelerator"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CustomRoutingAccelerators:
    import capo_global_accelerator.types.custom_routing_accelerator

    out: CustomRoutingAccelerators = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.custom_routing_accelerator._deserialize_aws_json_1_1(
                item
            )
        )
    return out
