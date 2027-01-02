"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RemoveTrustStoreRevocationsOutput``."""

from typing_extensions import TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element


class RemoveTrustStoreRevocationsOutput(TypedDict, closed=True):
    pass


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RemoveTrustStoreRevocationsOutput:
    out: RemoveTrustStoreRevocationsOutput = {}  # type: ignore[typeddict-item]
    return out
