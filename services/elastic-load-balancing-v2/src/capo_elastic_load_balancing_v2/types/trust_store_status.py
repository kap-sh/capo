"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TrustStoreStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

TrustStoreStatus: TypeAlias = Literal[
    "ACTIVE",
    "CREATING",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> TrustStoreStatus:
    return cast(TrustStoreStatus, text)


def _deserialize_query(el: Element) -> TrustStoreStatus:
    return _from_query_text(el.text or "")
