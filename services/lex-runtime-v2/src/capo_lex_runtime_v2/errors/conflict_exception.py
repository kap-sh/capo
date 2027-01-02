"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#ConflictException``."""

import json
from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_lex_runtime_v2._protocol.eventstream import Message
from capo_lex_runtime_v2.errors import ServiceError

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.string


class ConflictException_(TypedDict, closed=True):
    message: "capo_lex_runtime_v2.types.string.String"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConflictException_:
    out: ConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class ConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lexruntimev2#ConflictException``."""

    code: str | None = "ConflictException"

    def __init__(
        self,
        data: ConflictException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ConflictException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConflictException":
        return cls(_deserialize_json(data), message, response=response)


def _deserialize_event_json(message: Message) -> ConflictException_:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ConflictException_ = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
