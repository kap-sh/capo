"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_agent_registry_control.errors import ServiceError

if TYPE_CHECKING:
    import capo_agent_registry_control.types.validation_exception_field_list
    import capo_agent_registry_control.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "str"
    reason: "capo_agent_registry_control.types.validation_exception_reason.ValidationExceptionReason"
    """<p>The reason the request failed validation.</p>"""
    field_list: NotRequired[
        "capo_agent_registry_control.types.validation_exception_field_list.ValidationExceptionFieldList"
    ]
    """<p>The list of input fields that failed validation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_agent_registry_control.types.validation_exception_reason

        out["reason"] = (
            capo_agent_registry_control.types.validation_exception_reason._deserialize_json(
                data["reason"]
            )
        )
    else:
        out["reason"] = "FieldValidationFailed"
    if data.get("fieldList") is not None:
        import capo_agent_registry_control.types.validation_exception_field_list

        out["field_list"] = (
            capo_agent_registry_control.types.validation_exception_field_list._deserialize_json(
                data["fieldList"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.agentregistrycontrol#ValidationException``."""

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
