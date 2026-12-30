"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackInstanceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackInstanceStatus: TypeAlias = Literal[
    "CURRENT",
    "OUTDATED",
    "INOPERABLE",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StackInstanceStatus:
    return cast(StackInstanceStatus, text)


def deserialize_query(el: Element) -> StackInstanceStatus:
    return from_query_text(el.text or "")
