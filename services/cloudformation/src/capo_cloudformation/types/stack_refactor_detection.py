"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorDetection``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackRefactorDetection: TypeAlias = Literal[
    "AUTO",
    "MANUAL",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StackRefactorDetection:
    return cast(StackRefactorDetection, text)


def deserialize_query(el: Element) -> StackRefactorDetection:
    return from_query_text(el.text or "")
