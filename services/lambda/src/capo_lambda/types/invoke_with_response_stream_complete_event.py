"""Generated from Smithy shape ``com.amazonaws.lambda#InvokeWithResponseStreamCompleteEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_lambda._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_lambda.types.string


class InvokeWithResponseStreamCompleteEvent(TypedDict, closed=True):
    error_code: NotRequired["capo_lambda.types.string.String"]
    """<p>An error code.</p>"""
    error_details: NotRequired["capo_lambda.types.string.String"]
    """<p>The details of any returned error.</p>"""
    log_result: NotRequired["capo_lambda.types.string.String"]
    """<p>The last 4 KB of the execution log, which is base64-encoded.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvokeWithResponseStreamCompleteEvent:
    out: InvokeWithResponseStreamCompleteEvent = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorDetails") is not None:
        out["error_details"] = data["ErrorDetails"]
    if data.get("LogResult") is not None:
        out["log_result"] = data["LogResult"]
    return out


def _deserialize_event_json(message: Message) -> InvokeWithResponseStreamCompleteEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: InvokeWithResponseStreamCompleteEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
