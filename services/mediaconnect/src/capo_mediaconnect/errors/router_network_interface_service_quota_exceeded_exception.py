"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterNetworkInterfaceServiceQuotaExceededException``."""

import zapros
from typing_extensions import TypedDict

from capo_mediaconnect.errors import ServiceError


class RouterNetworkInterfaceServiceQuotaExceededException_(TypedDict, closed=True):
    message: "str"


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> RouterNetworkInterfaceServiceQuotaExceededException_:
    out: RouterNetworkInterfaceServiceQuotaExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class RouterNetworkInterfaceServiceQuotaExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.mediaconnect#RouterNetworkInterfaceServiceQuotaExceededException``."""

    code: str | None = "RouterNetworkInterfaceServiceQuotaExceededException"

    def __init__(
        self,
        data: RouterNetworkInterfaceServiceQuotaExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="RouterNetworkInterfaceServiceQuotaExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "RouterNetworkInterfaceServiceQuotaExceededException":
        return cls(_deserialize_json(data), message, response=response)
