"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityOutboundSignerStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

workloadIdentityOutboundSignerStatusType: TypeAlias = Literal[
    "IN_TRANSITION",
    "ACTIVE",
    "VALIDATING",
    "INACTIVE",
]


# --- awsQuery ser/de ---
def to_query_text(value: workloadIdentityOutboundSignerStatusType) -> str:
    return value


def from_query_text(text: str) -> workloadIdentityOutboundSignerStatusType:
    return cast(workloadIdentityOutboundSignerStatusType, text)


def serialize_query(
    value: workloadIdentityOutboundSignerStatusType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> workloadIdentityOutboundSignerStatusType:
    return from_query_text(el.text or "")
