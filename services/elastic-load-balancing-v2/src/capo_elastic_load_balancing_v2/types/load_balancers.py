"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#LoadBalancers``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.load_balancer

LoadBalancers: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.load_balancer.LoadBalancer"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LoadBalancers:
    import capo_elastic_load_balancing_v2.types.load_balancer

    out: LoadBalancers = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.load_balancer._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LoadBalancers:
    import capo_elastic_load_balancing_v2.types.load_balancer

    out: LoadBalancers = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.load_balancer._deserialize_query(child)
        )
    return out
