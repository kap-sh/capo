"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ClientCertificateIdentityFilterAction``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

ClientCertificateIdentityFilterAction: TypeAlias = Literal["accept",]


# --- awsQuery ser/de ---
def to_query_text(value: ClientCertificateIdentityFilterAction) -> str:
    return value


def from_query_text(text: str) -> ClientCertificateIdentityFilterAction:
    return cast(ClientCertificateIdentityFilterAction, text)


def serialize_query(
    value: ClientCertificateIdentityFilterAction,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> ClientCertificateIdentityFilterAction:
    return from_query_text(el.text or "")
