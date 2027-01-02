"""Generated from Smithy shape ``com.amazonaws.autoscaling#DescribeLifecycleHooksType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.lifecycle_hook_names
    import capo_auto_scaling.types.xml_string_max_len255


class DescribeLifecycleHooksType(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    lifecycle_hook_names: NotRequired[
        "capo_auto_scaling.types.lifecycle_hook_names.LifecycleHookNames"
    ]
    """<p>The names of one or more lifecycle hooks. If you omit this property, all lifecycle hooks are described.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeLifecycleHooksType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "lifecycle_hook_names" in value:
        import capo_auto_scaling.types.lifecycle_hook_names

        capo_auto_scaling.types.lifecycle_hook_names._serialize_query(
            value["lifecycle_hook_names"], pairs, f"{key_prefix}LifecycleHookNames"
        )
