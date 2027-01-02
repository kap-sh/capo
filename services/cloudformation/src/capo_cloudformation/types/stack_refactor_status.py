"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackRefactorStatus: TypeAlias = Literal[
    "CREATE_IN_PROGRESS",
    "CREATE_COMPLETE",
    "CREATE_FAILED",
    "DELETE_IN_PROGRESS",
    "DELETE_COMPLETE",
    "DELETE_FAILED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackRefactorStatus:
    return cast(StackRefactorStatus, text)


def _deserialize_query(el: Element) -> StackRefactorStatus:
    return _from_query_text(el.text or "")
