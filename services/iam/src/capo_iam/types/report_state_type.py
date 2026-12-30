"""Generated from Smithy shape ``com.amazonaws.iam#ReportStateType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

ReportStateType: TypeAlias = Literal[
    "STARTED",
    "INPROGRESS",
    "COMPLETE",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ReportStateType:
    return cast(ReportStateType, text)


def deserialize_query(el: Element) -> ReportStateType:
    return from_query_text(el.text or "")
