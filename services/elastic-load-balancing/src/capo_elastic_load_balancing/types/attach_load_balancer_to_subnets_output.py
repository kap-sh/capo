"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#AttachLoadBalancerToSubnetsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.subnets


class AttachLoadBalancerToSubnetsOutput(TypedDict, closed=True):
    subnets: NotRequired["capo_elastic_load_balancing.types.subnets.Subnets"]
    """<p>The IDs of the subnets attached to the load balancer.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AttachLoadBalancerToSubnetsOutput:
    out: AttachLoadBalancerToSubnetsOutput = {}  # type: ignore[typeddict-item]
    child_subnets = el.find("Subnets")
    if child_subnets is not None:
        import capo_elastic_load_balancing.types.subnets

        out["subnets"] = capo_elastic_load_balancing.types.subnets._deserialize_query(
            child_subnets
        )
    return out
