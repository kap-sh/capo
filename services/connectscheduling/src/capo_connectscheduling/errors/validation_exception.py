"""Generated from Smithy shape ``com.amazonaws.connectscheduling#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_connectscheduling.errors import ServiceError

if TYPE_CHECKING:
    import capo_connectscheduling.types.message
    import capo_connectscheduling.types.validation_exception_field_list
    import capo_connectscheduling.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "capo_connectscheduling.types.message.Message"
    reason: NotRequired[
        "capo_connectscheduling.types.validation_exception_reason.ValidationExceptionReason"
    ]
    """<p>The reason the input failed validation. Branch on this value rather than on the message wording.</p>"""
    field_list: NotRequired[
        "capo_connectscheduling.types.validation_exception_field_list.ValidationExceptionFieldList"
    ]
    """<p>The specific input fields that failed validation, when <code>Reason</code> is <code>FIELD_VALIDATION_FAILED</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("Reason") is not None:
        import capo_connectscheduling.types.validation_exception_reason

        out["reason"] = (
            capo_connectscheduling.types.validation_exception_reason._deserialize_json(
                data["Reason"]
            )
        )
    if data.get("FieldList") is not None:
        import capo_connectscheduling.types.validation_exception_field_list

        out["field_list"] = (
            capo_connectscheduling.types.validation_exception_field_list._deserialize_json(
                data["FieldList"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.connectscheduling#ValidationException``."""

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
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(_deserialize_json(data), message, response=response)
