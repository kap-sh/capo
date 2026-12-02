"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#RequestPayloadBlob``."""

import base64
from typing import TypeAlias

"""Inference request payload, at most 10 MiB. A larger request is rejected with PayloadTooLargeException (413). Redacted from logs, metrics and traces."""
RequestPayloadBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def serialize_json(value: RequestPayloadBlob) -> str:
    return base64.b64encode(value).decode("ascii")


def deserialize_json(data: str) -> RequestPayloadBlob:
    return base64.b64decode(data)
