"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#LoadBalancerAddresses``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.load_balancer_address

LoadBalancerAddresses: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.load_balancer_address.LoadBalancerAddress"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LoadBalancerAddresses:
    import capo_elastic_load_balancing_v2.types.load_balancer_address

    out: LoadBalancerAddresses = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.load_balancer_address._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LoadBalancerAddresses:
    import capo_elastic_load_balancing_v2.types.load_balancer_address

    out: LoadBalancerAddresses = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.load_balancer_address._deserialize_query(
                child
            )
        )
    return out
