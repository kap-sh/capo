"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetDriftStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackSetDriftStatus: TypeAlias = Literal[
    "DRIFTED",
    "IN_SYNC",
    "NOT_CHECKED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StackSetDriftStatus:
    return cast(StackSetDriftStatus, text)


def deserialize_query(el: Element) -> StackSetDriftStatus:
    return from_query_text(el.text or "")
