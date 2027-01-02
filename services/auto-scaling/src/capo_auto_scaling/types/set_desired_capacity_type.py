"""Generated from Smithy shape ``com.amazonaws.autoscaling#SetDesiredCapacityType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.auto_scaling_group_desired_capacity
    import capo_auto_scaling.types.honor_cooldown
    import capo_auto_scaling.types.xml_string_max_len255


class SetDesiredCapacityType(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    desired_capacity: NotRequired[
        "capo_auto_scaling.types.auto_scaling_group_desired_capacity.AutoScalingGroupDesiredCapacity"
    ]
    """<p>The desired capacity is the initial capacity of the Auto Scaling group after this operation completes and the capacity it attempts to maintain.</p>"""
    honor_cooldown: NotRequired["capo_auto_scaling.types.honor_cooldown.HonorCooldown"]
    """<p>Indicates whether Amazon EC2 Auto Scaling waits for the cooldown period to complete before initiating a scaling activity to set your Auto Scaling group to its new capacity. By default, Amazon EC2 Auto Scaling does not honor the cooldown period during manual scaling activities.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SetDesiredCapacityType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "desired_capacity" in value:
        pairs.append((f"{key_prefix}DesiredCapacity", str(value["desired_capacity"])))
    if "honor_cooldown" in value:
        pairs.append(
            (
                f"{key_prefix}HonorCooldown",
                "true" if value["honor_cooldown"] else "false",
            )
        )
