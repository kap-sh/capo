"""Generated from Smithy shape ``com.amazonaws.cloudformation#OperationType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

OperationType: TypeAlias = Literal[
    "CREATE_STACK",
    "UPDATE_STACK",
    "DELETE_STACK",
    "CONTINUE_ROLLBACK",
    "ROLLBACK",
    "CREATE_CHANGESET",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> OperationType:
    return cast(OperationType, text)


def deserialize_query(el: Element) -> OperationType:
    return from_query_text(el.text or "")
