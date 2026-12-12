"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#QuicCidEncryptionSecretStatusEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

QuicCidEncryptionSecretStatusEnum: TypeAlias = Literal[
    "active",
    "impaired",
]


# --- awsQuery ser/de ---
def to_query_text(value: QuicCidEncryptionSecretStatusEnum) -> str:
    return value


def from_query_text(text: str) -> QuicCidEncryptionSecretStatusEnum:
    return cast(QuicCidEncryptionSecretStatusEnum, text)


def serialize_query(
    value: QuicCidEncryptionSecretStatusEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> QuicCidEncryptionSecretStatusEnum:
    return from_query_text(el.text or "")
