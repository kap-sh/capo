"""Generated from Smithy shape ``com.amazonaws.autoscaling#LoadBalancerStates``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.load_balancer_state

LoadBalancerStates: TypeAlias = list[
    "capo_auto_scaling.types.load_balancer_state.LoadBalancerState"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> LoadBalancerStates:
    import capo_auto_scaling.types.load_balancer_state

    out: LoadBalancerStates = []
    for child in el.findall("member"):
        out.append(
            capo_auto_scaling.types.load_balancer_state._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> LoadBalancerStates:
    import capo_auto_scaling.types.load_balancer_state

    out: LoadBalancerStates = []
    for child in parent.findall(tag):
        out.append(
            capo_auto_scaling.types.load_balancer_state._deserialize_query(child)
        )
    return out
