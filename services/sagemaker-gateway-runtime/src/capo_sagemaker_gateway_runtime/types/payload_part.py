"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#PayloadPart``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_sagemaker_gateway_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_sagemaker_gateway_runtime.types.stream_chunk_blob


class PayloadPart(TypedDict, closed=True):
    bytes: NotRequired[
        "capo_sagemaker_gateway_runtime.types.stream_chunk_blob.StreamChunkBlob"
    ]
    """The bytes of this part: a chunk of the model server's server-sent event (SSE) stream."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PayloadPart:
    out: PayloadPart = {}  # type: ignore[typeddict-item]
    return out


def _deserialize_event_json(message: Message) -> PayloadPart:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: PayloadPart = {}  # type: ignore[typeddict-item]
    if payload:
        out["bytes"] = payload
    return out


def _redact_sensitive(value: PayloadPart) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "bytes" in value:
        out["bytes"] = "*** Sensitive Data Redacted ***"
    return out
