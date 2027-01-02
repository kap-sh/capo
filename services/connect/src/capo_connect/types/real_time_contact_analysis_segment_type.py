"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisSegmentType``."""

from typing import Literal, TypeAlias

RealTimeContactAnalysisSegmentType: TypeAlias = Literal[
    "Transcript",
    "Categories",
    "Issues",
    "Event",
    "Attachments",
    "PostContactSummary",
    "ExtractedInformation",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RealTimeContactAnalysisSegmentType) -> str:
    return value
