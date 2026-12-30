"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityOutboundSignerDeletionStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

workloadIdentityOutboundSignerDeletionStatusType: TypeAlias = Literal["SUCCEEDED",]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> workloadIdentityOutboundSignerDeletionStatusType:
    return cast(workloadIdentityOutboundSignerDeletionStatusType, text)


def deserialize_query(el: Element) -> workloadIdentityOutboundSignerDeletionStatusType:
    return from_query_text(el.text or "")
