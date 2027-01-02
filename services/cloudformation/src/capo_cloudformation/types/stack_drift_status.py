"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackDriftStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackDriftStatus: TypeAlias = Literal[
    "DRIFTED",
    "IN_SYNC",
    "UNKNOWN",
    "NOT_CHECKED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackDriftStatus:
    return cast(StackDriftStatus, text)


def _deserialize_query(el: Element) -> StackDriftStatus:
    return _from_query_text(el.text or "")
