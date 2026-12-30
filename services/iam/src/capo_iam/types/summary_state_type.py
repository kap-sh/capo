"""Generated from Smithy shape ``com.amazonaws.iam#summaryStateType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

summaryStateType: TypeAlias = Literal[
    "AVAILABLE",
    "NOT_AVAILABLE",
    "NOT_SUPPORTED",
    "FAILED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> summaryStateType:
    return cast(summaryStateType, text)


def deserialize_query(el: Element) -> summaryStateType:
    return from_query_text(el.text or "")
