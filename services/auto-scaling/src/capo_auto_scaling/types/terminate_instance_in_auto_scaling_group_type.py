"""Generated from Smithy shape ``com.amazonaws.autoscaling#TerminateInstanceInAutoScalingGroupType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.should_decrement_desired_capacity
    import capo_auto_scaling.types.termination_instance_ids
    import capo_auto_scaling.types.xml_string_max_len19
    import capo_auto_scaling.types.xml_string_max_len255


class TerminateInstanceInAutoScalingGroupType(TypedDict, closed=True):
    instance_id: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len19.XmlStringMaxLen19"
    ]
    """<p>The ID of the instance.</p>"""
    instance_ids: NotRequired[
        "capo_auto_scaling.types.termination_instance_ids.TerminationInstanceIds"
    ]
    """<p>The IDs of the instances. You can specify up to 100 instances.</p> <p>This parameter requires that you also specify <code>AutoScalingGroupName</code>.</p>"""
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group. Required when using <code>InstanceIds</code>.</p>"""
    should_decrement_desired_capacity: NotRequired[
        "capo_auto_scaling.types.should_decrement_desired_capacity.ShouldDecrementDesiredCapacity"
    ]
    """<p>Indicates whether terminating the instance also decrements the size of the Auto Scaling group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TerminateInstanceInAutoScalingGroupType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "instance_ids" in value:
        import capo_auto_scaling.types.termination_instance_ids

        capo_auto_scaling.types.termination_instance_ids._serialize_query(
            value["instance_ids"], pairs, f"{key_prefix}InstanceIds"
        )
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "should_decrement_desired_capacity" in value:
        pairs.append(
            (
                f"{key_prefix}ShouldDecrementDesiredCapacity",
                "true" if value["should_decrement_desired_capacity"] else "false",
            )
        )
