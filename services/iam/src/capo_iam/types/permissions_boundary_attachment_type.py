"""Generated from Smithy shape ``com.amazonaws.iam#PermissionsBoundaryAttachmentType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

PermissionsBoundaryAttachmentType: TypeAlias = Literal["PermissionsBoundaryPolicy",]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> PermissionsBoundaryAttachmentType:
    return cast(PermissionsBoundaryAttachmentType, text)


def deserialize_query(el: Element) -> PermissionsBoundaryAttachmentType:
    return from_query_text(el.text or "")
