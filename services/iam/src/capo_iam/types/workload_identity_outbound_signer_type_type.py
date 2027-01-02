"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityOutboundSignerTypeType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

workloadIdentityOutboundSignerTypeType: TypeAlias = Literal[
    "X509",
    "JWT",
]


# --- awsQuery ser/de ---
def _to_query_text(value: workloadIdentityOutboundSignerTypeType) -> str:
    return value


def _from_query_text(text: str) -> workloadIdentityOutboundSignerTypeType:
    return cast(workloadIdentityOutboundSignerTypeType, text)


def _serialize_query(
    value: workloadIdentityOutboundSignerTypeType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> workloadIdentityOutboundSignerTypeType:
    return _from_query_text(el.text or "")
