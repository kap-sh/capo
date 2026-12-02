"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#ServiceUnavailableException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_appconfigcloudextension.errors import ServiceError

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.service_unavailable_reason


class ServiceUnavailableException_(TypedDict, closed=True):
    message: "str"
    """A description of the error."""
    reason: "capo_appconfigcloudextension.types.service_unavailable_reason.ServiceUnavailableReason"
    """Why the request can't be served now."""
    extension: NotRequired["str"]
    """The Extension the request is for, when the reason concerns one."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ServiceUnavailableException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    import capo_appconfigcloudextension.types.service_unavailable_reason

    out["reason"] = (
        capo_appconfigcloudextension.types.service_unavailable_reason.serialize_aws_json_1_1(
            value["reason"]
        )
    )
    if "extension" in value:
        out["extension"] = value["extension"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ServiceUnavailableException_:
    out: ServiceUnavailableException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_appconfigcloudextension.types.service_unavailable_reason

        out["reason"] = (
            capo_appconfigcloudextension.types.service_unavailable_reason.deserialize_aws_json_1_1(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_appconfigcloudextension.types.service_unavailable_reason.ServiceUnavailableReason",
            "",
        )
    if data.get("extension") is not None:
        out["extension"] = data["extension"]
    return out


class ServiceUnavailableException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appconfigcloudextension#ServiceUnavailableException``."""

    code: str | None = "ServiceUnavailableException"

    def __init__(
        self,
        data: ServiceUnavailableException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=True,
            code="ServiceUnavailableException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceUnavailableException":
        return cls(deserialize_aws_json_1_1(data), message, response=response)
