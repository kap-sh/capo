"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetOperationResultStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackSetOperationResultStatus: TypeAlias = Literal[
    "PENDING",
    "RUNNING",
    "SUCCEEDED",
    "FAILED",
    "CANCELLED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackSetOperationResultStatus:
    return cast(StackSetOperationResultStatus, text)


def _deserialize_query(el: Element) -> StackSetOperationResultStatus:
    return _from_query_text(el.text or "")
