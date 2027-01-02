"""Generated from Smithy shape ``com.amazonaws.rdsdata#HttpEndpointNotEnabledException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_rds_data.errors import ServiceError

if TYPE_CHECKING:
    import capo_rds_data.types.error_message


class HttpEndpointNotEnabledException_(TypedDict, closed=True):
    message: NotRequired["capo_rds_data.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HttpEndpointNotEnabledException_:
    out: HttpEndpointNotEnabledException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class HttpEndpointNotEnabledException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.rdsdata#HttpEndpointNotEnabledException``."""

    code: str | None = "HttpEndpointNotEnabledException"

    def __init__(
        self,
        data: HttpEndpointNotEnabledException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="HttpEndpointNotEnabledException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "HttpEndpointNotEnabledException":
        return cls(_deserialize_json(data), message, response=response)
