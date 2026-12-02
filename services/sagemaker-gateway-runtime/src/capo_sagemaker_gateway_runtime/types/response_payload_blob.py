"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#ResponsePayloadBlob``."""

import base64
from typing import TypeAlias

"""Buffered inference response payload, at most 10 MiB. A larger response fails with BadGatewayException (502); use InvokeGlobalInferenceGatewayWithResponseStream for larger output. Redacted from logs, metrics and traces."""
ResponsePayloadBlob: TypeAlias = bytes


# --- restJson1 ser/de ---
def serialize_json(value: ResponsePayloadBlob) -> str:
    return base64.b64encode(value).decode("ascii")


def deserialize_json(data: str) -> ResponsePayloadBlob:
    return base64.b64decode(data)
