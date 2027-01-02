"""Generated from Smithy shape ``com.amazonaws.ecs#CapacityProviders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.capacity_provider

CapacityProviders: TypeAlias = list["capo_ecs.types.capacity_provider.CapacityProvider"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CapacityProviders:
    import capo_ecs.types.capacity_provider

    out: CapacityProviders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.capacity_provider._deserialize_aws_json_1_1(item))
    return out
