"""Generated from Smithy shape ``com.amazonaws.sagemakerruntimehttp2#ResponsePayloadPart``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_sagemaker_runtime_http2._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_sagemaker_runtime_http2.types.sensitive_blob


class ResponsePayloadPart(TypedDict, closed=True):
    bytes: NotRequired[
        "capo_sagemaker_runtime_http2.types.sensitive_blob.SensitiveBlob"
    ]
    """<p>The payload bytes.</p>"""
    data_type: NotRequired["str"]
    """<p>Data type header. Can be one of these possible values: "UTF8", "BINARY".</p>"""
    completion_state: NotRequired["str"]
    """<p>Completion state header. Can be one of these possible values: "PARTIAL", "COMPLETE".</p>"""
    p: NotRequired["str"]
    """<p>Padding string for alignment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResponsePayloadPart:
    out: ResponsePayloadPart = {}  # type: ignore[typeddict-item]
    return out


def _deserialize_event_json(message: Message) -> ResponsePayloadPart:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ResponsePayloadPart = {}  # type: ignore[typeddict-item]
    if "DataType" in headers:
        out["data_type"] = headers["DataType"]  # ty: ignore[invalid-assignment]
    if "CompletionState" in headers:
        out["completion_state"] = headers["CompletionState"]  # ty: ignore[invalid-assignment]
    if "P" in headers:
        out["p"] = headers["P"]  # ty: ignore[invalid-assignment]
    if payload:
        out["bytes"] = payload
    return out


def _redact_sensitive(value: ResponsePayloadPart) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "bytes" in value:
        out["bytes"] = "*** Sensitive Data Redacted ***"
    return out
