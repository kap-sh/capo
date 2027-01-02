"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#ServiceUnavailableException``."""

import json
from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_transcribe_streaming._protocol.eventstream import Message
from capo_transcribe_streaming.errors import ServiceError

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.string


class ServiceUnavailableException_(TypedDict, closed=True):
    message: NotRequired["capo_transcribe_streaming.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceUnavailableException_:
    out: ServiceUnavailableException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class ServiceUnavailableException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.transcribestreaming#ServiceUnavailableException``."""

    code: str | None = "ServiceUnavailableException"

    def __init__(
        self,
        data: ServiceUnavailableException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceUnavailableException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceUnavailableException":
        return cls(_deserialize_json(data), message, response=response)


def _deserialize_event_json(message: Message) -> ServiceUnavailableException_:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ServiceUnavailableException_ = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
