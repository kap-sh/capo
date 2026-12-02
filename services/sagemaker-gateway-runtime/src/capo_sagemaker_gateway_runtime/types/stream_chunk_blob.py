"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#StreamChunkBlob``."""

import base64
from typing import TypeAlias

"""One chunk of the streaming response, carried in a PayloadPart event. A streaming response has no total size limit. Redacted from logs, metrics and traces."""
StreamChunkBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def serialize_json(value: StreamChunkBlob) -> str:
    return base64.b64encode(value).decode("ascii")


def deserialize_json(data: str) -> StreamChunkBlob:
    return base64.b64decode(data)
