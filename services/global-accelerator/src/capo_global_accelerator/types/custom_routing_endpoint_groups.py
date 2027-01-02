"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#CustomRoutingEndpointGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_endpoint_group

CustomRoutingEndpointGroups: TypeAlias = list[
    "capo_global_accelerator.types.custom_routing_endpoint_group.CustomRoutingEndpointGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CustomRoutingEndpointGroups:
    import capo_global_accelerator.types.custom_routing_endpoint_group

    out: CustomRoutingEndpointGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_global_accelerator.types.custom_routing_endpoint_group._deserialize_aws_json_1_1(
                item
            )
        )
    return out
