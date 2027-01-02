"""Generated from Smithy shape ``com.amazonaws.autoscaling#AttachLoadBalancersType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.load_balancer_names
    import capo_auto_scaling.types.xml_string_max_len255


class AttachLoadBalancersType(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    load_balancer_names: NotRequired[
        "capo_auto_scaling.types.load_balancer_names.LoadBalancerNames"
    ]
    """<p>The names of the load balancers. You can specify up to 10 load balancers.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AttachLoadBalancersType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "load_balancer_names" in value:
        import capo_auto_scaling.types.load_balancer_names

        capo_auto_scaling.types.load_balancer_names._serialize_query(
            value["load_balancer_names"], pairs, f"{key_prefix}LoadBalancerNames"
        )
