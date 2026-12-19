"""Generated from Smithy shape ``com.amazonaws.appmonetization#ThrottlingException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import ServiceError

if TYPE_CHECKING:
    import capo_appmonetization.types.error_message


class ThrottlingException_(TypedDict, closed=True):
    message: "capo_appmonetization.types.error_message.ErrorMessage"
    """Human-readable description of the throttling condition."""
    service_code: NotRequired["str"]
    """Service Quotas identifier for the originating service."""
    quota_code: NotRequired["str"]
    """Service Quotas identifier for the throttled quota."""
    retry_after_seconds: NotRequired["int"]
    """Advice to clients on when the call can be safely retried."""


# --- restJson1 ser/de ---
def serialize_json(value: ThrottlingException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "service_code" in value:
        out["serviceCode"] = value["service_code"]
    if "quota_code" in value:
        out["quotaCode"] = value["quota_code"]
    return out


def deserialize_json(data: dict) -> ThrottlingException_:
    out: ThrottlingException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("serviceCode") is not None:
        out["service_code"] = data["serviceCode"]
    if data.get("quotaCode") is not None:
        out["quota_code"] = data["quotaCode"]
    return out


class ThrottlingException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appmonetization#ThrottlingException``."""

    code: str | None = "ThrottlingException"

    def __init__(
        self,
        data: ThrottlingException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=True,
            is_retryable=True,
            code="ThrottlingException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ThrottlingException":
        out = deserialize_json(data)
        if "Retry-After" in response.headers:
            try:
                out["retry_after_seconds"] = int(response.headers["Retry-After"])
            except (ValueError, TypeError):
                pass
        return cls(out, message, response=response)
