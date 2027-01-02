"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#CreateLoadBalancerPolicyOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class CreateLoadBalancerPolicyOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateLoadBalancerPolicyOutput:
    out: CreateLoadBalancerPolicyOutput = {}  # type: ignore[typeddict-item]
    return out
