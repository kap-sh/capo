"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackDriftDetectionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

StackDriftDetectionStatus: TypeAlias = Literal[
    "DETECTION_IN_PROGRESS",
    "DETECTION_FAILED",
    "DETECTION_COMPLETE",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StackDriftDetectionStatus:
    return cast(StackDriftDetectionStatus, text)


def _deserialize_query(el: Element) -> StackDriftDetectionStatus:
    return _from_query_text(el.text or "")
