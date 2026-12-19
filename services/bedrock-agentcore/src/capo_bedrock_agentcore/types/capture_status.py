"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CaptureStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a capture.</p>"""
CaptureStatus: TypeAlias = Literal[
    "CAPTURE_PENDING",
    "CAPTURED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: CaptureStatus) -> str:
    return value


def deserialize_json(data: str) -> CaptureStatus:
    return cast(CaptureStatus, data)
