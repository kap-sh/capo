"""Generated from Smithy shape ``com.amazonaws.apigateway#ServiceUnavailableException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_api_gateway.errors import ServiceError

if TYPE_CHECKING:
    import capo_api_gateway.types.string


class ServiceUnavailableException_(TypedDict, closed=True):
    retry_after_seconds: NotRequired["capo_api_gateway.types.string.String"]
    message: NotRequired["capo_api_gateway.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceUnavailableException_:
    out: ServiceUnavailableException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ServiceUnavailableException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.apigateway#ServiceUnavailableException``."""

    code: str | None = "ServiceUnavailableException"

    def __init__(
        self,
        data: ServiceUnavailableException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceUnavailableException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceUnavailableException":
        out = _deserialize_json(data)
        if "Retry-After" in response.headers:
            out["retry_after_seconds"] = response.headers["Retry-After"]
        return cls(out, message, response=response)
