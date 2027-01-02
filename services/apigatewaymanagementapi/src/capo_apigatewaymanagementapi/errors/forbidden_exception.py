"""Generated from Smithy shape ``com.amazonaws.apigatewaymanagementapi#ForbiddenException``."""

import zapros
from typing_extensions import TypedDict

from capo_apigatewaymanagementapi.errors import ServiceError


class ForbiddenException_(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ForbiddenException_:
    out: ForbiddenException_ = {}  # type: ignore[typeddict-item]
    return out


class ForbiddenException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.apigatewaymanagementapi#ForbiddenException``."""

    code: str | None = "ForbiddenException"

    def __init__(
        self,
        data: ForbiddenException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ForbiddenException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ForbiddenException":
        return cls(_deserialize_json(data), message, response=response)
