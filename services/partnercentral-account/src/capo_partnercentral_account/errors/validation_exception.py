"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_partnercentral_account.errors import ServiceError

if TYPE_CHECKING:
    import capo_partnercentral_account.types.validation_error_list
    import capo_partnercentral_account.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "str"
    reason: "capo_partnercentral_account.types.validation_exception_reason.ValidationExceptionReason"
    """<p>The reason for the validation failure.</p>"""
    error_details: NotRequired[
        "capo_partnercentral_account.types.validation_error_list.ValidationErrorList"
    ]
    """<p>A list of detailed validation errors that occurred during request processing.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("Reason") is not None:
        import capo_partnercentral_account.types.validation_exception_reason

        out["reason"] = (
            capo_partnercentral_account.types.validation_exception_reason._deserialize_aws_json_1_0(
                data["Reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_partnercentral_account.types.validation_exception_reason.ValidationExceptionReason",
            "",
        )
    if data.get("ErrorDetails") is not None:
        import capo_partnercentral_account.types.validation_error_list

        out["error_details"] = (
            capo_partnercentral_account.types.validation_error_list._deserialize_aws_json_1_0(
                data["ErrorDetails"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.partnercentralaccount#ValidationException``."""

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
    def _from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(_deserialize_aws_json_1_0(data), message, response=response)
