"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#IngestProtocol``."""

from typing import Literal, TypeAlias, cast

IngestProtocol: TypeAlias = Literal[
    "RTMP",
    "RTMPS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IngestProtocol) -> str:
    return value


def _deserialize_json(data: str) -> IngestProtocol:
    return cast(IngestProtocol, data)
