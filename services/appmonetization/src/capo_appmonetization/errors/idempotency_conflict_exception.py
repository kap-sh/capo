"""Generated from Smithy shape ``com.amazonaws.appmonetization#IdempotencyConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_appmonetization.errors import ServiceError

if TYPE_CHECKING:
    import capo_appmonetization.types.error_message


class IdempotencyConflictException_(TypedDict, closed=True):
    message: "capo_appmonetization.types.error_message.ErrorMessage"
    """Human-readable description of the token conflict. Names clientToken as the field at fault."""


# --- restJson1 ser/de ---
def serialize_json(value: IdempotencyConflictException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> IdempotencyConflictException_:
    out: IdempotencyConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class IdempotencyConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appmonetization#IdempotencyConflictException``."""

    code: str | None = "IdempotencyConflictException"

    def __init__(
        self,
        data: IdempotencyConflictException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="IdempotencyConflictException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "IdempotencyConflictException":
        return cls(deserialize_json(data), message, response=response)
