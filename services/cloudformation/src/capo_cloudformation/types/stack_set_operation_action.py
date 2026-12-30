"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetOperationAction``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackSetOperationAction: TypeAlias = Literal[
    "CREATE",
    "UPDATE",
    "DELETE",
    "DETECT_DRIFT",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StackSetOperationAction:
    return cast(StackSetOperationAction, text)


def deserialize_query(el: Element) -> StackSetOperationAction:
    return from_query_text(el.text or "")
