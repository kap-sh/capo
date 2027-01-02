"""Generated from Smithy shape ``com.amazonaws.lexruntimeservice#BadGatewayException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lex_runtime_service.errors import ServiceError

if TYPE_CHECKING:
    import capo_lex_runtime_service.types.error_message


class BadGatewayException_(TypedDict, closed=True):
    message: NotRequired["capo_lex_runtime_service.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BadGatewayException_:
    out: BadGatewayException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class BadGatewayException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lexruntimeservice#BadGatewayException``."""

    code: str | None = "BadGatewayException"

    def __init__(
        self,
        data: BadGatewayException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="BadGatewayException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "BadGatewayException":
        return cls(_deserialize_json(data), message, response=response)
