"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackInstanceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackInstanceStatus: TypeAlias = Literal[
    "CURRENT",
    "OUTDATED",
    "INOPERABLE",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackInstanceStatus:
    return cast(StackInstanceStatus, text)


def _deserialize_query(el: Element) -> StackInstanceStatus:
    return _from_query_text(el.text or "")
