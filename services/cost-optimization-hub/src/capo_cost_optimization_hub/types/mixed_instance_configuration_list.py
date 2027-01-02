"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#MixedInstanceConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.mixed_instance_configuration

MixedInstanceConfigurationList: TypeAlias = list[
    "capo_cost_optimization_hub.types.mixed_instance_configuration.MixedInstanceConfiguration"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> MixedInstanceConfigurationList:
    import capo_cost_optimization_hub.types.mixed_instance_configuration

    out: MixedInstanceConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_optimization_hub.types.mixed_instance_configuration._deserialize_aws_json_1_0(
                item
            )
        )
    return out
