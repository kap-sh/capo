"""Generated from Smithy shape ``com.amazonaws.autoscaling#DetachLoadBalancersResultType``."""

from typing_extensions import TypedDict

from capo_auto_scaling._protocol.xml import Element


class DetachLoadBalancersResultType(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DetachLoadBalancersResultType:
    out: DetachLoadBalancersResultType = {}  # type: ignore[typeddict-item]
    return out
