"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#ThrottlingException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_appconfigcloudextension.errors import ServiceError

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.throttling_reason


class ThrottlingException_(TypedDict, closed=True):
    message: "str"
    """A description of the error."""
    reason: "capo_appconfigcloudextension.types.throttling_reason.ThrottlingReason"
    """What throttled the call."""
    retry_after_seconds: NotRequired["int"]
    """Not set by AWS SDK clients: AWS Cloud Extensions sends the retry delay, in seconds, only in the Retry-After response header."""
    extension: "str"
    """The Extension the call is for."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ThrottlingException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    import capo_appconfigcloudextension.types.throttling_reason

    out["reason"] = (
        capo_appconfigcloudextension.types.throttling_reason.serialize_aws_json_1_1(
            value["reason"]
        )
    )
    if "retry_after_seconds" in value:
        out["retryAfterSeconds"] = value["retry_after_seconds"]
    out["extension"] = value["extension"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ThrottlingException_:
    out: ThrottlingException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_appconfigcloudextension.types.throttling_reason

        out["reason"] = (
            capo_appconfigcloudextension.types.throttling_reason.deserialize_aws_json_1_1(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_appconfigcloudextension.types.throttling_reason.ThrottlingReason", ""
        )
    if data.get("retryAfterSeconds") is not None:
        out["retry_after_seconds"] = data["retryAfterSeconds"]
    if data.get("extension") is not None:
        out["extension"] = data["extension"]
    else:
        out["extension"] = ""
    return out


class ThrottlingException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appconfigcloudextension#ThrottlingException``."""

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
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ThrottlingException":
        return cls(deserialize_aws_json_1_1(data), message, response=response)
