"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DeleteLoadBalancerPolicyOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class DeleteLoadBalancerPolicyOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteLoadBalancerPolicyOutput:
    out: DeleteLoadBalancerPolicyOutput = {}  # type: ignore[typeddict-item]
    return out
