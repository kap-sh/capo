"""Generated from Smithy shape ``com.amazonaws.polly#UnsupportedPlsAlphabetException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_polly.errors import ServiceError

if TYPE_CHECKING:
    import capo_polly.types.error_message


class UnsupportedPlsAlphabetException_(TypedDict, closed=True):
    message: NotRequired["capo_polly.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnsupportedPlsAlphabetException_:
    out: UnsupportedPlsAlphabetException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class UnsupportedPlsAlphabetException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.polly#UnsupportedPlsAlphabetException``."""

    code: str | None = "UnsupportedPlsAlphabetException"

    def __init__(
        self,
        data: UnsupportedPlsAlphabetException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="UnsupportedPlsAlphabetException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "UnsupportedPlsAlphabetException":
        return cls(_deserialize_json(data), message, response=response)
