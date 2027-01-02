"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorActionType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackRefactorActionType: TypeAlias = Literal[
    "MOVE",
    "CREATE",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackRefactorActionType:
    return cast(StackRefactorActionType, text)


def _deserialize_query(el: Element) -> StackRefactorActionType:
    return _from_query_text(el.text or "")
