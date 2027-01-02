"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#ResourceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.resource_type

ResourceTypeList: TypeAlias = list[
    "capo_cost_optimization_hub.types.resource_type.ResourceType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceTypeList) -> list:
    import capo_cost_optimization_hub.types.resource_type

    out: list = []
    for item in value:
        out.append(
            capo_cost_optimization_hub.types.resource_type._serialize_aws_json_1_0(item)
        )
    return out
