"""Generated from Smithy shape ``com.amazonaws.lambda#InvokeResponseStreamUpdate``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_lambda._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_lambda.types.blob


class InvokeResponseStreamUpdate(TypedDict, closed=True):
    payload: NotRequired["capo_lambda.types.blob.Blob"]
    """<p>Data returned by your Lambda function.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvokeResponseStreamUpdate:
    out: InvokeResponseStreamUpdate = {}  # type: ignore[typeddict-item]
    return out


def _deserialize_event_json(message: Message) -> InvokeResponseStreamUpdate:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: InvokeResponseStreamUpdate = {}  # type: ignore[typeddict-item]
    if payload:
        out["payload"] = payload
    return out


def _redact_sensitive(value: InvokeResponseStreamUpdate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "payload" in value:
        out["payload"] = "*** Sensitive Data Redacted ***"
    return out
