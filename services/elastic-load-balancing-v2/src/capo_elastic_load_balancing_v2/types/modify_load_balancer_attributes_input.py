"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ModifyLoadBalancerAttributesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.load_balancer_arn
    import capo_elastic_load_balancing_v2.types.load_balancer_attributes


class ModifyLoadBalancerAttributesInput(TypedDict, closed=True):
    load_balancer_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.load_balancer_arn.LoadBalancerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the load balancer.</p>"""
    attributes: NotRequired[
        "capo_elastic_load_balancing_v2.types.load_balancer_attributes.LoadBalancerAttributes"
    ]
    """<p>The load balancer attributes.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyLoadBalancerAttributesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "load_balancer_arn" in value:
        pairs.append((f"{key_prefix}LoadBalancerArn", str(value["load_balancer_arn"])))
    if "attributes" in value:
        import capo_elastic_load_balancing_v2.types.load_balancer_attributes

        capo_elastic_load_balancing_v2.types.load_balancer_attributes._serialize_query(
            value["attributes"], pairs, f"{key_prefix}Attributes"
        )
