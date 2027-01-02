"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RemoveListenerCertificatesOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element


class RemoveListenerCertificatesOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RemoveListenerCertificatesOutput:
    out: RemoveListenerCertificatesOutput = {}  # type: ignore[typeddict-item]
    return out
