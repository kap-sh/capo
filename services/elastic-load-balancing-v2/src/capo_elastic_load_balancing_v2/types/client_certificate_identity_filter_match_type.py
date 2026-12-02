"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ClientCertificateIdentityFilterMatchType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

ClientCertificateIdentityFilterMatchType: TypeAlias = Literal[
    "exact",
    "prefix",
]


# --- awsQuery ser/de ---
def to_query_text(value: ClientCertificateIdentityFilterMatchType) -> str:
    return value


def from_query_text(text: str) -> ClientCertificateIdentityFilterMatchType:
    return cast(ClientCertificateIdentityFilterMatchType, text)


def serialize_query(
    value: ClientCertificateIdentityFilterMatchType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> ClientCertificateIdentityFilterMatchType:
    return from_query_text(el.text or "")
