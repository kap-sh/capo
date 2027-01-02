"""Generated from Smithy shape ``com.amazonaws.cloudformation#DifferenceType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

DifferenceType: TypeAlias = Literal[
    "ADD",
    "REMOVE",
    "NOT_EQUAL",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> DifferenceType:
    return cast(DifferenceType, text)


def _deserialize_query(el: Element) -> DifferenceType:
    return _from_query_text(el.text or "")
