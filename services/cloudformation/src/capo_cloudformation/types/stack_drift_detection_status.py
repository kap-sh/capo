"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackDriftDetectionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackDriftDetectionStatus: TypeAlias = Literal[
    "DETECTION_IN_PROGRESS",
    "DETECTION_FAILED",
    "DETECTION_COMPLETE",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StackDriftDetectionStatus:
    return cast(StackDriftDetectionStatus, text)


def deserialize_query(el: Element) -> StackDriftDetectionStatus:
    return from_query_text(el.text or "")
