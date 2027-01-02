"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CustomRoutingEndpointDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_endpoint_description

CustomRoutingEndpointDescriptions: TypeAlias = list[
    "capo_global_accelerator.types.custom_routing_endpoint_description.CustomRoutingEndpointDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CustomRoutingEndpointDescriptions:
    import capo_global_accelerator.types.custom_routing_endpoint_description

    out: CustomRoutingEndpointDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.custom_routing_endpoint_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
