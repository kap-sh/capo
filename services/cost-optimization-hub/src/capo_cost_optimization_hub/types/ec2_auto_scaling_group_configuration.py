"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#Ec2AutoScalingGroupConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_optimization_hub.types.allocation_strategy
    import capo_cost_optimization_hub.types.ec2_auto_scaling_group_type
    import capo_cost_optimization_hub.types.instance_configuration
    import capo_cost_optimization_hub.types.mixed_instance_configuration_list


class Ec2AutoScalingGroupConfiguration(TypedDict, closed=True):
    instance: NotRequired[
        "capo_cost_optimization_hub.types.instance_configuration.InstanceConfiguration"
    ]
    """<p>Details about the instance for the EC2 Auto Scaling group with a single instance type.</p>"""
    mixed_instances: NotRequired[
        "capo_cost_optimization_hub.types.mixed_instance_configuration_list.MixedInstanceConfigurationList"
    ]
    """<p>A list of instance types for an EC2 Auto Scaling group with mixed instance types.</p>"""
    type: NotRequired[
        "capo_cost_optimization_hub.types.ec2_auto_scaling_group_type.Ec2AutoScalingGroupType"
    ]
    """<p>The type of EC2 Auto Scaling group, showing whether it consists of a single instance type or mixed instance types.</p>"""
    allocation_strategy: NotRequired[
        "capo_cost_optimization_hub.types.allocation_strategy.AllocationStrategy"
    ]
    """<p>The strategy used for allocating instances, based on a predefined priority order or based on the lowest available price.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Ec2AutoScalingGroupConfiguration:
    out: Ec2AutoScalingGroupConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("instance") is not None:
        import capo_cost_optimization_hub.types.instance_configuration

        out["instance"] = (
            capo_cost_optimization_hub.types.instance_configuration._deserialize_aws_json_1_0(
                data["instance"]
            )
        )
    if data.get("mixedInstances") is not None:
        import capo_cost_optimization_hub.types.mixed_instance_configuration_list

        out["mixed_instances"] = (
            capo_cost_optimization_hub.types.mixed_instance_configuration_list._deserialize_aws_json_1_0(
                data["mixedInstances"]
            )
        )
    if data.get("type") is not None:
        import capo_cost_optimization_hub.types.ec2_auto_scaling_group_type

        out["type"] = (
            capo_cost_optimization_hub.types.ec2_auto_scaling_group_type._deserialize_aws_json_1_0(
                data["type"]
            )
        )
    if data.get("allocationStrategy") is not None:
        import capo_cost_optimization_hub.types.allocation_strategy

        out["allocation_strategy"] = (
            capo_cost_optimization_hub.types.allocation_strategy._deserialize_aws_json_1_0(
                data["allocationStrategy"]
            )
        )
    return out
