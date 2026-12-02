"""Generated from Smithy shape ``com.amazonaws.quicksight#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import ServiceError

if TYPE_CHECKING:
    import capo_quicksight.types.string
    import capo_quicksight.types.validation_exception_field_list


class ValidationException_(TypedDict, closed=True):
    message: "capo_quicksight.types.string.String"
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this request.</p>"""
    field_list: NotRequired[
        "capo_quicksight.types.validation_exception_field_list.ValidationExceptionFieldList"
    ]
    """<p>A list of the request fields that failed validation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ValidationException_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    if "request_id" in value:
        out["RequestId"] = value["request_id"]
    if "field_list" in value:
        import capo_quicksight.types.validation_exception_field_list

        out["FieldList"] = (
            capo_quicksight.types.validation_exception_field_list.serialize_json(
                value["field_list"]
            )
        )
    return out


def deserialize_json(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("FieldList") is not None:
        import capo_quicksight.types.validation_exception_field_list

        out["field_list"] = (
            capo_quicksight.types.validation_exception_field_list.deserialize_json(
                data["FieldList"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.quicksight#ValidationException``."""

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
