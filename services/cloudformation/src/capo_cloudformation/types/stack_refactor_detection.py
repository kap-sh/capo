"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackRefactorDetection``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackRefactorDetection: TypeAlias = Literal[
    "AUTO",
    "MANUAL",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackRefactorDetection:
    return cast(StackRefactorDetection, text)


def _deserialize_query(el: Element) -> StackRefactorDetection:
    return _from_query_text(el.text or "")
