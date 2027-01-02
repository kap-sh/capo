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
def _from_query_text(text: str) -> StackSetOperationStatus:
    return cast(StackSetOperationStatus, text)


def _deserialize_query(el: Element) -> StackSetOperationStatus:
    return _from_query_text(el.text or "")
