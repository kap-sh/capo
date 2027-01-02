"""Generated from Smithy shape ``com.amazonaws.polly#RecordingBytes``."""

import base64
from typing import TypeAlias

RecordingBytes: TypeAlias = bytes


# --- restJson1 ser/de ---
def _serialize_json(value: RecordingBytes) -> str:
    return base64.b64encode(value).decode("ascii")


def _deserialize_json(data: str) -> RecordingBytes:
    return base64.b64decode(data)
