"""Generated from Smithy shape ``com.amazonaws.cloudformation#TypeTestsStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

TypeTestsStatus: TypeAlias = Literal[
    "PASSED",
    "FAILED",
    "IN_PROGRESS",
    "NOT_TESTED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> TypeTestsStatus:
    return cast(TypeTestsStatus, text)


def _deserialize_query(el: Element) -> TypeTestsStatus:
    return _from_query_text(el.text or "")
