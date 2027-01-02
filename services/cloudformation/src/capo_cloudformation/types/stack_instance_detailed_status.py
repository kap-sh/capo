"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackInstanceDetailedStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackInstanceDetailedStatus: TypeAlias = Literal[
    "PENDING",
    "RUNNING",
    "SUCCEEDED",
    "FAILED",
    "CANCELLED",
    "INOPERABLE",
    "SKIPPED_SUSPENDED_ACCOUNT",
    "FAILED_IMPORT",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackInstanceDetailedStatus:
    return cast(StackInstanceDetailedStatus, text)


def _deserialize_query(el: Element) -> StackInstanceDetailedStatus:
    return _from_query_text(el.text or "")
