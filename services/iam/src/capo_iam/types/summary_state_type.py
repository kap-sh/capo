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
def _from_query_text(text: str) -> summaryStateType:
    return cast(summaryStateType, text)


def _deserialize_query(el: Element) -> summaryStateType:
    return _from_query_text(el.text or "")
