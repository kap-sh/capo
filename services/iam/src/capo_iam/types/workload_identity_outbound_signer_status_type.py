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
def _from_query_text(text: str) -> workloadIdentityOutboundSignerStatusType:
    return cast(workloadIdentityOutboundSignerStatusType, text)


def _deserialize_query(el: Element) -> workloadIdentityOutboundSignerStatusType:
    return _from_query_text(el.text or "")
