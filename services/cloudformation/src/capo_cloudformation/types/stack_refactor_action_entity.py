"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorActionEntity``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackRefactorActionEntity: TypeAlias = Literal[
    "RESOURCE",
    "STACK",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackRefactorActionEntity:
    return cast(StackRefactorActionEntity, text)


def _deserialize_query(el: Element) -> StackRefactorActionEntity:
    return _from_query_text(el.text or "")
