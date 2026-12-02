"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#RequestEntityTooLargeException``."""

import zapros
from typing_extensions import TypedDict

from capo_appconfigcloudextension.errors import ServiceError


class RequestEntityTooLargeException_(TypedDict, closed=True):
    message: "str"
    """A description of the error."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RequestEntityTooLargeException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> RequestEntityTooLargeException_:
    out: RequestEntityTooLargeException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class RequestEntityTooLargeException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appconfigcloudextension#RequestEntityTooLargeException``."""

    code: str | None = "RequestEntityTooLargeException"

    def __init__(
        self,
        data: RequestEntityTooLargeException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="RequestEntityTooLargeException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "RequestEntityTooLargeException":
        return cls(deserialize_aws_json_1_1(data), message, response=response)
