"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#ModifyLoadBalancerAttributesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.access_point_name
    import capo_elastic_load_balancing.types.load_balancer_attributes


class ModifyLoadBalancerAttributesOutput(TypedDict, closed=True):
    load_balancer_name: NotRequired[
        "capo_elastic_load_balancing.types.access_point_name.AccessPointName"
    ]
    """<p>The name of the load balancer.</p>"""
    load_balancer_attributes: NotRequired[
        "capo_elastic_load_balancing.types.load_balancer_attributes.LoadBalancerAttributes"
    ]
    """<p>Information about the load balancer attributes.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyLoadBalancerAttributesOutput:
    out: ModifyLoadBalancerAttributesOutput = {}  # type: ignore[typeddict-item]
    child_load_balancer_name = el.find("LoadBalancerName")
    if child_load_balancer_name is not None:
        out["load_balancer_name"] = str(child_load_balancer_name.text or "")
    child_load_balancer_attributes = el.find("LoadBalancerAttributes")
    if child_load_balancer_attributes is not None:
        import capo_elastic_load_balancing.types.load_balancer_attributes

        out["load_balancer_attributes"] = (
            capo_elastic_load_balancing.types.load_balancer_attributes._deserialize_query(
                child_load_balancer_attributes
            )
        )
    return out
