"""Generated from Smithy shape ``com.amazonaws.autoscaling#LoadBalancerTargetGroupStates``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.load_balancer_target_group_state

LoadBalancerTargetGroupStates: TypeAlias = list[
    "capo_auto_scaling.types.load_balancer_target_group_state.LoadBalancerTargetGroupState"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> LoadBalancerTargetGroupStates:
    import capo_auto_scaling.types.load_balancer_target_group_state

    out: LoadBalancerTargetGroupStates = []
    for child in el.findall("member"):
        out.append(
            capo_auto_scaling.types.load_balancer_target_group_state.deserialize_query(
                child
            )
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> LoadBalancerTargetGroupStates:
    import capo_auto_scaling.types.load_balancer_target_group_state

    out: LoadBalancerTargetGroupStates = []
    for child in parent.findall(tag):
        out.append(
            capo_auto_scaling.types.load_balancer_target_group_state.deserialize_query(
                child
            )
        )
    return out
