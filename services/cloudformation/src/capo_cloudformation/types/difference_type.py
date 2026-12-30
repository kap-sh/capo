"""Generated from Smithy shape ``com.amazonaws.cloudformation#DifferenceType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

DifferenceType: TypeAlias = Literal[
    "ADD",
    "REMOVE",
    "NOT_EQUAL",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> DifferenceType:
    return cast(DifferenceType, text)


def deserialize_query(el: Element) -> DifferenceType:
    return from_query_text(el.text or "")
