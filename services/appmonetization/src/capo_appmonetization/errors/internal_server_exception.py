"""Generated from Smithy shape ``com.amazonaws.appmonetization#InternalServerException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import ServiceError

if TYPE_CHECKING:
    import capo_appmonetization.types.error_message


class InternalServerException_(TypedDict, closed=True):
    message: "capo_appmonetization.types.error_message.ErrorMessage"
    """Human-readable description of the server error."""
    retry_after_seconds: NotRequired["int"]
    """Advice to clients on when the call can be safely retried."""


# --- restJson1 ser/de ---
def serialize_json(value: InternalServerException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> InternalServerException_:
    out: InternalServerException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class InternalServerException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appmonetization#InternalServerException``."""

    code: str | None = "InternalServerException"

    def __init__(
        self,
        data: InternalServerException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=True,
            code="InternalServerException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InternalServerException":
        out = deserialize_json(data)
        if "Retry-After" in response.headers:
            try:
                out["retry_after_seconds"] = int(response.headers["Retry-After"])
            except (ValueError, TypeError):
                pass
        return cls(out, message, response=response)
