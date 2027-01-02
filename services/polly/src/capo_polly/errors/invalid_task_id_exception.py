"""Generated from Smithy shape ``com.amazonaws.polly#InvalidTaskIdException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_polly.errors import ServiceError

if TYPE_CHECKING:
    import capo_polly.types.error_message


class InvalidTaskIdException_(TypedDict, closed=True):
    message: NotRequired["capo_polly.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidTaskIdException_:
    out: InvalidTaskIdException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidTaskIdException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.polly#InvalidTaskIdException``."""

    code: str | None = "InvalidTaskIdException"

    def __init__(
        self,
        data: InvalidTaskIdException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidTaskIdException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidTaskIdException":
        return cls(_deserialize_json(data), message, response=response)
