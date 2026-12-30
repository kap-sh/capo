"""Generated from Smithy shape ``com.amazonaws.cloudformation#StageStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StageStatus: TypeAlias = Literal[
    "PENDING",
    "NOT_APPLICABLE",
    "NOT_STARTED",
    "IN_PROGRESS",
    "SUCCEEDED",
    "PARTIAL_SUCCESS",
    "FAILED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StageStatus:
    return cast(StageStatus, text)


def deserialize_query(el: Element) -> StageStatus:
    return from_query_text(el.text or "")
