"""Generated from Smithy shape ``com.amazonaws.bedrockagent#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agent.errors import ServiceError

if TYPE_CHECKING:
    import capo_bedrock_agent.types.non_blank_string
    import capo_bedrock_agent.types.validation_exception_field_list


class ValidationException_(TypedDict, closed=True):
    message: NotRequired["capo_bedrock_agent.types.non_blank_string.NonBlankString"]
    field_list: NotRequired[
        "capo_bedrock_agent.types.validation_exception_field_list.ValidationExceptionFieldList"
    ]
    """<p>A list of objects containing fields that caused validation errors and their corresponding validation error messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("fieldList") is not None:
        import capo_bedrock_agent.types.validation_exception_field_list

        out["field_list"] = (
            capo_bedrock_agent.types.validation_exception_field_list._deserialize_json(
                data["fieldList"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.bedrockagent#ValidationException``."""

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
