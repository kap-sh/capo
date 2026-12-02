"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_appconfigcloudextension.errors import ServiceError

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.validation_errors
    import capo_appconfigcloudextension.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "str"
    """A description of the error."""
    reason: "capo_appconfigcloudextension.types.validation_exception_reason.ValidationExceptionReason"
    """Why the request is invalid."""
    errors: NotRequired[
        "capo_appconfigcloudextension.types.validation_errors.ValidationErrors"
    ]
    """The failures, when reason is FIELD_VALIDATION_FAILED. A configuration or flag that doesn't exist is a semanticError with problem RESOURCE_NOT_FOUND or FLAG_NOT_FOUND."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ValidationException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    import capo_appconfigcloudextension.types.validation_exception_reason

    out["reason"] = (
        capo_appconfigcloudextension.types.validation_exception_reason.serialize_aws_json_1_1(
            value["reason"]
        )
    )
    if "errors" in value:
        import capo_appconfigcloudextension.types.validation_errors

        out["errors"] = (
            capo_appconfigcloudextension.types.validation_errors.serialize_aws_json_1_1(
                value["errors"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_appconfigcloudextension.types.validation_exception_reason

        out["reason"] = (
            capo_appconfigcloudextension.types.validation_exception_reason.deserialize_aws_json_1_1(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_appconfigcloudextension.types.validation_exception_reason.ValidationExceptionReason",
            "",
        )
    if data.get("errors") is not None:
        import capo_appconfigcloudextension.types.validation_errors

        out["errors"] = (
            capo_appconfigcloudextension.types.validation_errors.deserialize_aws_json_1_1(
                data["errors"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appconfigcloudextension#ValidationException``."""

    code: str | None = "ValidationException"

    def __init__(
        self,
        data: ValidationException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ValidationException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(deserialize_aws_json_1_1(data), message, response=response)
