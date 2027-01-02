"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CallRateLimitExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_imagebuilder.errors import ServiceError

if TYPE_CHECKING:
    import capo_imagebuilder.types.error_message


class CallRateLimitExceededException_(TypedDict, closed=True):
    message: NotRequired["capo_imagebuilder.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CallRateLimitExceededException_:
    out: CallRateLimitExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class CallRateLimitExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.imagebuilder#CallRateLimitExceededException``."""

    code: str | None = "CallRateLimitExceededException"

    def __init__(
        self,
        data: CallRateLimitExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="CallRateLimitExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "CallRateLimitExceededException":
        return cls(_deserialize_json(data), message, response=response)
