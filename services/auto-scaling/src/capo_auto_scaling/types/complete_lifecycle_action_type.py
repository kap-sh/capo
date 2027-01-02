"""Generated from Smithy shape ``com.amazonaws.autoscaling#CompleteLifecycleActionType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.ascii_string_max_len255
    import capo_auto_scaling.types.lifecycle_action_result
    import capo_auto_scaling.types.lifecycle_action_token
    import capo_auto_scaling.types.resource_name
    import capo_auto_scaling.types.xml_string_max_len19


class CompleteLifecycleActionType(TypedDict, closed=True):
    lifecycle_hook_name: NotRequired[
        "capo_auto_scaling.types.ascii_string_max_len255.AsciiStringMaxLen255"
    ]
    """<p>The name of the lifecycle hook.</p>"""
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.resource_name.ResourceName"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    lifecycle_action_token: NotRequired[
        "capo_auto_scaling.types.lifecycle_action_token.LifecycleActionToken"
    ]
    """<p>A universally unique identifier (UUID) that identifies a specific lifecycle action associated with an instance. Amazon EC2 Auto Scaling sends this token to the notification target you specified when you created the lifecycle hook.</p>"""
    lifecycle_action_result: NotRequired[
        "capo_auto_scaling.types.lifecycle_action_result.LifecycleActionResult"
    ]
    """<p>The action for the group to take. You can specify either <code>CONTINUE</code> or <code>ABANDON</code>.</p>"""
    instance_id: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len19.XmlStringMaxLen19"
    ]
    """<p>The ID of the instance.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CompleteLifecycleActionType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "lifecycle_hook_name" in value:
        pairs.append(
            (f"{key_prefix}LifecycleHookName", str(value["lifecycle_hook_name"]))
        )
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "lifecycle_action_token" in value:
        pairs.append(
            (f"{key_prefix}LifecycleActionToken", str(value["lifecycle_action_token"]))
        )
    if "lifecycle_action_result" in value:
        pairs.append(
            (
                f"{key_prefix}LifecycleActionResult",
                str(value["lifecycle_action_result"]),
            )
        )
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
