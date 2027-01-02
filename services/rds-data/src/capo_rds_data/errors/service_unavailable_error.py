"""Generated from Smithy shape ``com.amazonaws.rdsdata#ServiceUnavailableError``."""

import zapros
from typing_extensions import TypedDict

from capo_rds_data.errors import ServiceError


class ServiceUnavailableError_(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceUnavailableError_:
    out: ServiceUnavailableError_ = {}  # type: ignore[typeddict-item]
    return out


class ServiceUnavailableError(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.rdsdata#ServiceUnavailableError``."""

    code: str | None = "ServiceUnavailableError"

    def __init__(
        self,
        data: ServiceUnavailableError_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceUnavailableError",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceUnavailableError":
        return cls(_deserialize_json(data), message, response=response)
