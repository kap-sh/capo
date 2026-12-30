"""Generated from Smithy shape ``com.amazonaws.autoscaling#DetachLoadBalancerTargetGroupsResultType``."""

from typing_extensions import TypedDict

from capo_auto_scaling._protocol.xml import Element


class DetachLoadBalancerTargetGroupsResultType(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> DetachLoadBalancerTargetGroupsResultType:
    out: DetachLoadBalancerTargetGroupsResultType = {}  # type: ignore[typeddict-item]
    return out
