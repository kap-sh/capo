"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#BadGatewayException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_appconfigcloudextension.errors import ServiceError

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.bad_gateway_reason


class BadGatewayException_(TypedDict, closed=True):
    message: "str"
    """A description of the error."""
    reason: "capo_appconfigcloudextension.types.bad_gateway_reason.BadGatewayReason"
    """Why no usable answer came back, and so what to fix."""
    extension: NotRequired["str"]
    """The Extension the request is for, when the reason concerns one."""
    version: NotRequired["str"]
    """The Extension's version, when the reason concerns one."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BadGatewayException_:
    out: BadGatewayException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_appconfigcloudextension.types.bad_gateway_reason

        out["reason"] = (
            capo_appconfigcloudextension.types.bad_gateway_reason._deserialize_aws_json_1_1(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_appconfigcloudextension.types.bad_gateway_reason.BadGatewayReason", ""
        )
    if data.get("extension") is not None:
        out["extension"] = data["extension"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out


class BadGatewayException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appconfigcloudextension#BadGatewayException``."""

    code: str | None = "BadGatewayException"

    def __init__(
        self,
        data: BadGatewayException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="BadGatewayException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "BadGatewayException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
