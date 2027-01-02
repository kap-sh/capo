"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ClientCertificateIdentityFilterAction``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

ClientCertificateIdentityFilterAction: TypeAlias = Literal["accept",]


# --- awsQuery ser/de ---
def _to_query_text(value: ClientCertificateIdentityFilterAction) -> str:
    return value


def _from_query_text(text: str) -> ClientCertificateIdentityFilterAction:
    return cast(ClientCertificateIdentityFilterAction, text)


def _serialize_query(
    value: ClientCertificateIdentityFilterAction,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ClientCertificateIdentityFilterAction:
    return _from_query_text(el.text or "")
