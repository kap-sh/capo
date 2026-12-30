"""Generated from Smithy shape ``com.amazonaws.cloudformation#ChangeSetStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ChangeSetStatus: TypeAlias = Literal[
    "CREATE_PENDING",
    "CREATE_IN_PROGRESS",
    "CREATE_COMPLETE",
    "DELETE_PENDING",
    "DELETE_IN_PROGRESS",
    "DELETE_COMPLETE",
    "DELETE_FAILED",
    "FAILED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ChangeSetStatus:
    return cast(ChangeSetStatus, text)


def deserialize_query(el: Element) -> ChangeSetStatus:
    return from_query_text(el.text or "")
