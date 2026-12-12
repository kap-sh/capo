"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#S3AccessException``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_partnercentral_analytics.errors import ServiceError


class S3AccessException_(TypedDict, closed=True):
    message: NotRequired["str"]


# --- restJson1 ser/de ---
def serialize_json(value: S3AccessException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> S3AccessException_:
    out: S3AccessException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class S3AccessException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.partnercentralanalytics#S3AccessException``."""

    code: str | None = "S3AccessException"

    def __init__(
        self,
        data: S3AccessException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="S3AccessException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "S3AccessException":
        return cls(deserialize_json(data), message, response=response)
