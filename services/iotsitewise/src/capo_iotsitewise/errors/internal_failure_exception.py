"""Generated from Smithy shape ``com.amazonaws.iotsitewise#InternalFailureException``."""

import json
from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_iotsitewise._protocol.eventstream import Message
from capo_iotsitewise.errors import ServiceError

if TYPE_CHECKING:
    import capo_iotsitewise.types.error_message


class InternalFailureException_(TypedDict, closed=True):
    message: "capo_iotsitewise.types.error_message.ErrorMessage"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InternalFailureException_:
    out: InternalFailureException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class InternalFailureException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iotsitewise#InternalFailureException``."""

    code: str | None = "InternalFailureException"

    def __init__(
        self,
        data: InternalFailureException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="InternalFailureException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InternalFailureException":
        return cls(_deserialize_json(data), message, response=response)


def _deserialize_event_json(message: Message) -> InternalFailureException_:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: InternalFailureException_ = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
