"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#ThrottlingException``."""

import json
from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_lex_runtime_v2._protocol.eventstream import Message
from capo_lex_runtime_v2.errors import ServiceError

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.string


class ThrottlingException_(TypedDict, closed=True):
    message: "capo_lex_runtime_v2.types.string.String"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThrottlingException_:
    out: ThrottlingException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class ThrottlingException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lexruntimev2#ThrottlingException``."""

    code: str | None = "ThrottlingException"

    def __init__(
        self,
        data: ThrottlingException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ThrottlingException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ThrottlingException":
        return cls(_deserialize_json(data), message, response=response)


def _deserialize_event_json(message: Message) -> ThrottlingException_:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ThrottlingException_ = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
