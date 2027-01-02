"""Generated from Smithy shape ``com.amazonaws.autoscaling#CancelInstanceRefreshType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.boolean_type
    import capo_auto_scaling.types.xml_string_max_len255


class CancelInstanceRefreshType(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    wait_for_transitioning_instances: NotRequired[
        "capo_auto_scaling.types.boolean_type.BooleanType"
    ]
    """<p>When cancelling an instance refresh, this indicates whether to wait for in-flight launches and terminations to complete. The default is true.</p> <p>When set to false, Amazon EC2 Auto Scaling cancels the instance refresh without waiting for any pending launches or terminations to complete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CancelInstanceRefreshType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "wait_for_transitioning_instances" in value:
        pairs.append(
            (
                f"{key_prefix}WaitForTransitioningInstances",
                "true" if value["wait_for_transitioning_instances"] else "false",
            )
        )
