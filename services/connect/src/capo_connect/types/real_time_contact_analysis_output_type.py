"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisOutputType``."""

from typing import Literal, TypeAlias

RealTimeContactAnalysisOutputType: TypeAlias = Literal[
    "Raw",
    "Redacted",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RealTimeContactAnalysisOutputType) -> str:
    return value
