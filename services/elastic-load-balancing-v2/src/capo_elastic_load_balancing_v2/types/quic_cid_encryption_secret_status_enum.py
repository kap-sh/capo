"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#QuicCidEncryptionSecretStatusEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

QuicCidEncryptionSecretStatusEnum: TypeAlias = Literal[
    "active",
    "impaired",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> QuicCidEncryptionSecretStatusEnum:
    return cast(QuicCidEncryptionSecretStatusEnum, text)


def _deserialize_query(el: Element) -> QuicCidEncryptionSecretStatusEnum:
    return _from_query_text(el.text or "")
