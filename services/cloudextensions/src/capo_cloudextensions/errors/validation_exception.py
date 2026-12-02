"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudextensions.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudextensions.types.validation_errors
    import capo_cloudextensions.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "str"
    """A short summary that is the same for every ValidationException. Read reason and errors for the details."""
    reason: "capo_cloudextensions.types.validation_exception_reason.ValidationExceptionReason"
    """A machine-readable classification of the validation failure."""
    errors: NotRequired["capo_cloudextensions.types.validation_errors.ValidationErrors"]
    """A list of specific field-level validation errors, when available."""


# --- restJson1 ser/de ---
def serialize_json(value: ValidationException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    import capo_cloudextensions.types.validation_exception_reason

    out["reason"] = (
        capo_cloudextensions.types.validation_exception_reason.serialize_json(
            value["reason"]
        )
    )
    if "errors" in value:
        import capo_cloudextensions.types.validation_errors

        out["errors"] = capo_cloudextensions.types.validation_errors.serialize_json(
            value["errors"]
        )
    return out


def deserialize_json(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_cloudextensions.types.validation_exception_reason

        out["reason"] = (
            capo_cloudextensions.types.validation_exception_reason.deserialize_json(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_cloudextensions.types.validation_exception_reason.ValidationExceptionReason",
            "",
        )
    if data.get("errors") is not None:
        import capo_cloudextensions.types.validation_errors

        out["errors"] = capo_cloudextensions.types.validation_errors.deserialize_json(
            data["errors"]
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudextensions#ValidationException``."""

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
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(deserialize_json(data), message, response=response)
