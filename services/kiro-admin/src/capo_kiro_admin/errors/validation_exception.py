"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_kiro_admin.errors import ServiceError

if TYPE_CHECKING:
    import capo_kiro_admin.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "str"
    """A description of the error."""
    reason: (
        "capo_kiro_admin.types.validation_exception_reason.ValidationExceptionReason"
    )
    """Why the request failed validation."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_kiro_admin.types.validation_exception_reason

        out["reason"] = (
            capo_kiro_admin.types.validation_exception_reason._deserialize_aws_json_1_0(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_kiro_admin.types.validation_exception_reason.ValidationExceptionReason",
            "",
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_kiro_admin.types.validation_exception_reason

        out["reason"] = (
            capo_kiro_admin.types.validation_exception_reason._deserialize_cbor(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_kiro_admin.types.validation_exception_reason.ValidationExceptionReason",
            "",
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.kiroadmin#ValidationException``."""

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

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(_deserialize_cbor(data), message, response=response)
