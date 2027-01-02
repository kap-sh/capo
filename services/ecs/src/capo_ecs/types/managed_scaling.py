"""Generated from Smithy shape ``com.amazonaws.ecs#ManagedScaling``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.managed_scaling_instance_warmup_period
    import capo_ecs.types.managed_scaling_status
    import capo_ecs.types.managed_scaling_step_size
    import capo_ecs.types.managed_scaling_target_capacity


class ManagedScaling(TypedDict, closed=True):
    status: NotRequired["capo_ecs.types.managed_scaling_status.ManagedScalingStatus"]
    """<p>Determines whether to use managed scaling for the capacity provider.</p>"""
    target_capacity: NotRequired[
        "capo_ecs.types.managed_scaling_target_capacity.ManagedScalingTargetCapacity"
    ]
    """<p>The target capacity utilization as a percentage for the capacity provider. The specified value must be greater than <code>0</code> and less than or equal to <code>100</code>. For example, if you want the capacity provider to maintain 10% spare capacity, then that means the utilization is 90%, so use a <code>targetCapacity</code> of <code>90</code>. The default value of <code>100</code> percent results in the Amazon EC2 instances in your Auto Scaling group being completely used.</p>"""
    minimum_scaling_step_size: NotRequired[
        "capo_ecs.types.managed_scaling_step_size.ManagedScalingStepSize"
    ]
    """<p>The minimum number of Amazon EC2 instances that Amazon ECS will scale out at one time. The scale in process is not affected by this parameter If this parameter is omitted, the default value of <code>1</code> is used.</p> <p>When additional capacity is required, Amazon ECS will scale up the minimum scaling step size even if the actual demand is less than the minimum scaling step size.</p>"""
    maximum_scaling_step_size: NotRequired[
        "capo_ecs.types.managed_scaling_step_size.ManagedScalingStepSize"
    ]
    """<p>The maximum number of Amazon EC2 instances that Amazon ECS will scale out at one time. If this parameter is omitted, the default value of <code>10000</code> is used.</p>"""
    instance_warmup_period: NotRequired[
        "capo_ecs.types.managed_scaling_instance_warmup_period.ManagedScalingInstanceWarmupPeriod"
    ]
    """<p>The period of time, in seconds, after a newly launched Amazon EC2 instance can contribute to CloudWatch metrics for Auto Scaling group. If this parameter is omitted, the default value of <code>300</code> seconds is used.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ManagedScaling) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_ecs.types.managed_scaling_status

        out["status"] = capo_ecs.types.managed_scaling_status._serialize_aws_json_1_1(
            value["status"]
        )
    if "target_capacity" in value:
        out["targetCapacity"] = value["target_capacity"]
    if "minimum_scaling_step_size" in value:
        out["minimumScalingStepSize"] = value["minimum_scaling_step_size"]
    if "maximum_scaling_step_size" in value:
        out["maximumScalingStepSize"] = value["maximum_scaling_step_size"]
    if "instance_warmup_period" in value:
        out["instanceWarmupPeriod"] = value["instance_warmup_period"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ManagedScaling:
    out: ManagedScaling = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_ecs.types.managed_scaling_status

        out["status"] = capo_ecs.types.managed_scaling_status._deserialize_aws_json_1_1(
            data["status"]
        )
    if data.get("targetCapacity") is not None:
        out["target_capacity"] = data["targetCapacity"]
    if data.get("minimumScalingStepSize") is not None:
        out["minimum_scaling_step_size"] = data["minimumScalingStepSize"]
    if data.get("maximumScalingStepSize") is not None:
        out["maximum_scaling_step_size"] = data["maximumScalingStepSize"]
    if data.get("instanceWarmupPeriod") is not None:
        out["instance_warmup_period"] = data["instanceWarmupPeriod"]
    return out
