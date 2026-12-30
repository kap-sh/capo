"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetOperationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackSetOperationStatus: TypeAlias = Literal[
    "RUNNING",
    "SUCCEEDED",
    "FAILED",
    "STOPPING",
    "STOPPED",
    "QUEUED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StackSetOperationStatus:
    return cast(StackSetOperationStatus, text)


def deserialize_query(el: Element) -> StackSetOperationStatus:
    return from_query_text(el.text or "")
