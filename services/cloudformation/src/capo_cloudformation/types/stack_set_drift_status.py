"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetDriftStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackSetDriftStatus: TypeAlias = Literal[
    "DRIFTED",
    "IN_SYNC",
    "NOT_CHECKED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackSetDriftStatus:
    return cast(StackSetDriftStatus, text)


def _deserialize_query(el: Element) -> StackSetDriftStatus:
    return _from_query_text(el.text or "")
