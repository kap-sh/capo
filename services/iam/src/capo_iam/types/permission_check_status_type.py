"""Generated from Smithy shape ``com.amazonaws.iam#permissionCheckStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

permissionCheckStatusType: TypeAlias = Literal[
    "COMPLETE",
    "IN_PROGRESS",
    "FAILED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> permissionCheckStatusType:
    return cast(permissionCheckStatusType, text)


def deserialize_query(el: Element) -> permissionCheckStatusType:
    return from_query_text(el.text or "")
