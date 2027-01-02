"""Generated from Smithy shape ``com.amazonaws.iam#permissionCheckStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

permissionCheckStatusType: TypeAlias = Literal[
    "COMPLETE",
    "IN_PROGRESS",
    "FAILED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> permissionCheckStatusType:
    return cast(permissionCheckStatusType, text)


def _deserialize_query(el: Element) -> permissionCheckStatusType:
    return _from_query_text(el.text or "")
