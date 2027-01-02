"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CaptureStrategy``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies when the funds for a payment intent are captured.</p>"""
CaptureStrategy: TypeAlias = Literal[
    "INSTANT",
    "FUTURE",
    "SETUP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CaptureStrategy) -> str:
    return value


def _deserialize_json(data: str) -> CaptureStrategy:
    return cast(CaptureStrategy, data)
