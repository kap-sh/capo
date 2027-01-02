"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ClientCertificateIdentityFilterField``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

ClientCertificateIdentityFilterField: TypeAlias = Literal[
    "subject-cn",
    "subject-ou",
    "san-dns",
    "san-uri",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ClientCertificateIdentityFilterField) -> str:
    return value


def _from_query_text(text: str) -> ClientCertificateIdentityFilterField:
    return cast(ClientCertificateIdentityFilterField, text)


def _serialize_query(
    value: ClientCertificateIdentityFilterField,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ClientCertificateIdentityFilterField:
    return _from_query_text(el.text or "")
