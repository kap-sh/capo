"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#CreateLoadBalancerListenerOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class CreateLoadBalancerListenerOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateLoadBalancerListenerOutput:
    out: CreateLoadBalancerListenerOutput = {}  # type: ignore[typeddict-item]
    return out
