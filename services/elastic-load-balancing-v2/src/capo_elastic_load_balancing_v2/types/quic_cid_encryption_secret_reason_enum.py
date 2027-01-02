"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#QuicCidEncryptionSecretReasonEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

QuicCidEncryptionSecretReasonEnum: TypeAlias = Literal[
    "Secret.AccessDenied",
    "Secret.Deleted",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> QuicCidEncryptionSecretReasonEnum:
    return cast(QuicCidEncryptionSecretReasonEnum, text)


def _deserialize_query(el: Element) -> QuicCidEncryptionSecretReasonEnum:
    return _from_query_text(el.text or "")
