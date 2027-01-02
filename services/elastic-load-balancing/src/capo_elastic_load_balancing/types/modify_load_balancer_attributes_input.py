"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#ModifyLoadBalancerAttributesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.load_balancer_attributes


class ModifyLoadBalancerAttributesInput(TypedDict, closed=True):
    load_balancer_name: (
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    )
    """<p>The name of the load balancer.</p>"""
    load_balancer_attributes: "capo_elastic_load_balancing.types.load_balancer_attributes.LoadBalancerAttributes"
    """<p>The attributes for the load balancer.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyLoadBalancerAttributesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}LoadBalancerName", str(value["load_balancer_name"])))
    import capo_elastic_load_balancing.types.load_balancer_attributes

    capo_elastic_load_balancing.types.load_balancer_attributes._serialize_query(
        value["load_balancer_attributes"], pairs, f"{key_prefix}LoadBalancerAttributes"
    )
