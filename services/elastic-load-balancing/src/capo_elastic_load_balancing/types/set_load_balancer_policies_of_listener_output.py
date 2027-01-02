"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#SetLoadBalancerPoliciesOfListenerOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class SetLoadBalancerPoliciesOfListenerOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SetLoadBalancerPoliciesOfListenerOutput:
    out: SetLoadBalancerPoliciesOfListenerOutput = {}  # type: ignore[typeddict-item]
    return out
