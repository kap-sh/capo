"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_bedrock_data_automation.errors import ServiceError

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.non_blank_string
    import capo_bedrock_data_automation.types.validation_exception_field_list


class ValidationException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_bedrock_data_automation.types.non_blank_string.NonBlankString"
    ]
    field_list: NotRequired[
        "capo_bedrock_data_automation.types.validation_exception_field_list.ValidationExceptionFieldList"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("fieldList") is not None:
        import capo_bedrock_data_automation.types.validation_exception_field_list

        out["field_list"] = (
            capo_bedrock_data_automation.types.validation_exception_field_list._deserialize_json(
                data["fieldList"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.bedrockdataautomation#ValidationException``."""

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
