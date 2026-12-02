"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityOutboundSignerTypeType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

workloadIdentityOutboundSignerTypeType: TypeAlias = Literal[
    "X509",
    "JWT",
]


# --- awsQuery ser/de ---
def to_query_text(value: workloadIdentityOutboundSignerTypeType) -> str:
    return value


def from_query_text(text: str) -> workloadIdentityOutboundSignerTypeType:
    return cast(workloadIdentityOutboundSignerTypeType, text)


def serialize_query(
    value: workloadIdentityOutboundSignerTypeType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> workloadIdentityOutboundSignerTypeType:
    return from_query_text(el.text or "")
