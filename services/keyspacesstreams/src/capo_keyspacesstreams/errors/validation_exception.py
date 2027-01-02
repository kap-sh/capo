"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_keyspacesstreams.errors import ServiceError

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.validation_exception_type


class ValidationException_(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>The input fails to satisfy the constraints specified by the service. Check the error details and modify your request.</p>"""
    error_code: NotRequired[
        "capo_keyspacesstreams.types.validation_exception_type.ValidationExceptionType"
    ]
    """<p>An error occurred validating your request. See the error message for details.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("errorCode") is not None:
        import capo_keyspacesstreams.types.validation_exception_type

        out["error_code"] = (
            capo_keyspacesstreams.types.validation_exception_type._deserialize_aws_json_1_0(
                data["errorCode"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.keyspacesstreams#ValidationException``."""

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
