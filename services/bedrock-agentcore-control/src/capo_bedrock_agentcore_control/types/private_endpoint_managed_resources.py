"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PrivateEndpointManagedResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.managed_resource_details

PrivateEndpointManagedResources: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.managed_resource_details.ManagedResourceDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrivateEndpointManagedResources:
    import capo_bedrock_agentcore_control.types.managed_resource_details

    out: PrivateEndpointManagedResources = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.managed_resource_details._deserialize_json(
                item
            )
        )
    return out
