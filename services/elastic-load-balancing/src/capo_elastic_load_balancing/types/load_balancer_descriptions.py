"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#LoadBalancerDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.load_balancer_description

LoadBalancerDescriptions: TypeAlias = list[
    "capo_elastic_load_balancing.types.load_balancer_description.LoadBalancerDescription"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LoadBalancerDescriptions:
    import capo_elastic_load_balancing.types.load_balancer_description

    out: LoadBalancerDescriptions = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing.types.load_balancer_description._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LoadBalancerDescriptions:
    import capo_elastic_load_balancing.types.load_balancer_description

    out: LoadBalancerDescriptions = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing.types.load_balancer_description._deserialize_query(
                child
            )
        )
    return out
