"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CustomRoutingDestinationDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_destination_description

CustomRoutingDestinationDescriptions: TypeAlias = list[
    "capo_global_accelerator.types.custom_routing_destination_description.CustomRoutingDestinationDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CustomRoutingDestinationDescriptions:
    import capo_global_accelerator.types.custom_routing_destination_description

    out: CustomRoutingDestinationDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.custom_routing_destination_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
