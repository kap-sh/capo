"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ClientCertificateIdentityFilterMatchType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

ClientCertificateIdentityFilterMatchType: TypeAlias = Literal[
    "exact",
    "prefix",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ClientCertificateIdentityFilterMatchType) -> str:
    return value


def _from_query_text(text: str) -> ClientCertificateIdentityFilterMatchType:
    return cast(ClientCertificateIdentityFilterMatchType, text)


def _serialize_query(
    value: ClientCertificateIdentityFilterMatchType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ClientCertificateIdentityFilterMatchType:
    return _from_query_text(el.text or "")
