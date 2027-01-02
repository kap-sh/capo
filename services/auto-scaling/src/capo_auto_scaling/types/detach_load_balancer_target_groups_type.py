"""Generated from Smithy shape ``com.amazonaws.autoscaling#DetachLoadBalancerTargetGroupsType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.target_group_ar_ns
    import capo_auto_scaling.types.xml_string_max_len255


class DetachLoadBalancerTargetGroupsType(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    target_group_ar_ns: NotRequired[
        "capo_auto_scaling.types.target_group_ar_ns.TargetGroupARNs"
    ]
    """<p>The Amazon Resource Names (ARN) of the target groups. You can specify up to 10 target groups.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DetachLoadBalancerTargetGroupsType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "target_group_ar_ns" in value:
        import capo_auto_scaling.types.target_group_ar_ns

        capo_auto_scaling.types.target_group_ar_ns._serialize_query(
            value["target_group_ar_ns"], pairs, f"{key_prefix}TargetGroupARNs"
        )
