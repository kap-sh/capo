"""Generated from Smithy shape ``com.amazonaws.cloudtraildata#ChannelInsufficientPermission``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudtrail_data.errors import ServiceError


class ChannelInsufficientPermission_(TypedDict, closed=True):
    message: NotRequired["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelInsufficientPermission_:
    out: ChannelInsufficientPermission_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ChannelInsufficientPermission(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudtraildata#ChannelInsufficientPermission``."""

    code: str | None = "ChannelInsufficientPermission"

    def __init__(
        self,
        data: ChannelInsufficientPermission_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ChannelInsufficientPermission",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ChannelInsufficientPermission":
        return cls(_deserialize_json(data), message, response=response)
