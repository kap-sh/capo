"""Generated from Smithy shape ``com.amazonaws.mailmanager#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_mailmanager.errors import ServiceError

if TYPE_CHECKING:
    import capo_mailmanager.types.error_message
    import capo_mailmanager.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: NotRequired["capo_mailmanager.types.error_message.ErrorMessage"]
    reason: NotRequired[
        "capo_mailmanager.types.validation_exception_reason.ValidationExceptionReason"
    ]
    """<p>The reason that the validation failed. This field is present only when the failure has a specific reason. Valid values:</p> <ul> <li> <p> <code>SECRET_NOT_FOUND</code> – The secret with the specified Amazon Resource Name (ARN) does not exist, or it is in a different Region.</p> </li> <li> <p> <code>CANNOT_ACCESS_SECRET</code> – The resource policy of the secret does not allow access to the secret.</p> </li> <li> <p> <code>CANNOT_DECRYPT_SECRET</code> – The KMS key of the secret cannot decrypt the secret.</p> </li> <li> <p> <code>SECRET_HAS_INCORRECT_FORMAT</code> – The content of the secret is in a format that Amazon SES does not understand.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ValidationException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    if "reason" in value:
        import capo_mailmanager.types.validation_exception_reason

        out["Reason"] = (
            capo_mailmanager.types.validation_exception_reason.serialize_aws_json_1_0(
                value["reason"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Reason") is not None:
        import capo_mailmanager.types.validation_exception_reason

        out["reason"] = (
            capo_mailmanager.types.validation_exception_reason.deserialize_aws_json_1_0(
                data["Reason"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ValidationException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    if "reason" in value:
        import capo_mailmanager.types.validation_exception_reason

        out["Reason"] = (
            capo_mailmanager.types.validation_exception_reason.serialize_cbor(
                value["reason"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("Reason") is not None:
        import capo_mailmanager.types.validation_exception_reason

        out["reason"] = (
            capo_mailmanager.types.validation_exception_reason.deserialize_cbor(
                data["Reason"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.mailmanager#ValidationException``."""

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
    def from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(deserialize_aws_json_1_0(data), message, response=response)

    @classmethod
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(deserialize_cbor(data), message, response=response)
