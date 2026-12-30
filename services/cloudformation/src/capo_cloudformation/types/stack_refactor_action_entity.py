"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorActionEntity``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackRefactorActionEntity: TypeAlias = Literal[
    "RESOURCE",
    "STACK",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StackRefactorActionEntity:
    return cast(StackRefactorActionEntity, text)


def deserialize_query(el: Element) -> StackRefactorActionEntity:
    return from_query_text(el.text or "")
