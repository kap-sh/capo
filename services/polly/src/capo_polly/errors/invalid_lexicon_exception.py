"""Generated from Smithy shape ``com.amazonaws.polly#InvalidLexiconException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_polly.errors import ServiceError

if TYPE_CHECKING:
    import capo_polly.types.error_message


class InvalidLexiconException_(TypedDict, closed=True):
    message: NotRequired["capo_polly.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidLexiconException_:
    out: InvalidLexiconException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidLexiconException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.polly#InvalidLexiconException``."""

    code: str | None = "InvalidLexiconException"

    def __init__(
        self,
        data: InvalidLexiconException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidLexiconException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidLexiconException":
        return cls(_deserialize_json(data), message, response=response)
