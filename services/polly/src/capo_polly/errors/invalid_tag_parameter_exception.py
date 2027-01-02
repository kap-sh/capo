"""Generated from Smithy shape ``com.amazonaws.polly#InvalidTagParameterException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_polly.errors import ServiceError

if TYPE_CHECKING:
    import capo_polly.types.exception_message


class InvalidTagParameterException_(TypedDict, closed=True):
    message: NotRequired["capo_polly.types.exception_message.ExceptionMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidTagParameterException_:
    out: InvalidTagParameterException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidTagParameterException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.polly#InvalidTagParameterException``."""

    code: str | None = "InvalidTagParameterException"

    def __init__(
        self,
        data: InvalidTagParameterException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidTagParameterException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidTagParameterException":
        return cls(_deserialize_json(data), message, response=response)
