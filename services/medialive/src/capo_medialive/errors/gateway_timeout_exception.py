"""Generated from Smithy shape ``com.amazonaws.medialive#GatewayTimeoutException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_medialive.errors import ServiceError

if TYPE_CHECKING:
    import capo_medialive.types.__string


class GatewayTimeoutException_(TypedDict, closed=True):
    message: NotRequired["capo_medialive.types.__string.__string"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GatewayTimeoutException_:
    out: GatewayTimeoutException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class GatewayTimeoutException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.medialive#GatewayTimeoutException``."""

    code: str | None = "GatewayTimeoutException"

    def __init__(
        self,
        data: GatewayTimeoutException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="GatewayTimeoutException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "GatewayTimeoutException":
        return cls(_deserialize_json(data), message, response=response)
