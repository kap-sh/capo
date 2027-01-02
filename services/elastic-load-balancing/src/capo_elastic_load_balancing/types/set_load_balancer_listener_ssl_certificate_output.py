"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#SetLoadBalancerListenerSSLCertificateOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing._protocol.xml import Element


class SetLoadBalancerListenerSSLCertificateOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SetLoadBalancerListenerSSLCertificateOutput:
    out: SetLoadBalancerListenerSSLCertificateOutput = {}  # type: ignore[typeddict-item]
    return out
