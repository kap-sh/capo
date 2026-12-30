"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#QuicCidEncryptionSecretReasonEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

QuicCidEncryptionSecretReasonEnum: TypeAlias = Literal[
    "Secret.AccessDenied",
    "Secret.Deleted",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> QuicCidEncryptionSecretReasonEnum:
    return cast(QuicCidEncryptionSecretReasonEnum, text)


def deserialize_query(el: Element) -> QuicCidEncryptionSecretReasonEnum:
    return from_query_text(el.text or "")
