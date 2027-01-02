"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#SetLoadBalancerPoliciesForBackendServerOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class SetLoadBalancerPoliciesForBackendServerOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SetLoadBalancerPoliciesForBackendServerOutput:
    out: SetLoadBalancerPoliciesForBackendServerOutput = {}  # type: ignore[typeddict-item]
    return out
