"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackSetDriftDetectionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackSetDriftDetectionStatus: TypeAlias = Literal[
    "COMPLETED",
    "FAILED",
    "PARTIAL_SUCCESS",
    "IN_PROGRESS",
    "STOPPED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackSetDriftDetectionStatus:
    return cast(StackSetDriftDetectionStatus, text)


def _deserialize_query(el: Element) -> StackSetDriftDetectionStatus:
    return _from_query_text(el.text or "")
