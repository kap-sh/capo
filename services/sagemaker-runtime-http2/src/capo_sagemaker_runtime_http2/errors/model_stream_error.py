"""Generated from Smithy shape ``com.amazonaws.sagemakerruntimehttp2#ModelStreamError``."""

import json

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sagemaker_runtime_http2._protocol.eventstream import Message
from capo_sagemaker_runtime_http2.errors import ServiceError


class ModelStreamError_(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>Error message.</p>"""
    error_code: NotRequired["str"]
    """<p>Error code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ModelStreamError_:
    out: ModelStreamError_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    return out


class ModelStreamError(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sagemakerruntimehttp2#ModelStreamError``."""

    code: str | None = "ModelStreamError"

    def __init__(
        self,
        data: ModelStreamError_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ModelStreamError",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ModelStreamError":
        return cls(_deserialize_json(data), message, response=response)


def _deserialize_event_json(message: Message) -> ModelStreamError_:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ModelStreamError_ = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
