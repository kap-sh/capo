"""Generated from Smithy shape ``com.amazonaws.payments#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_payments.errors import ServiceError

if TYPE_CHECKING:
    import capo_payments.types.validation_exception_field_list
    import capo_payments.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "str"
    reason: "capo_payments.types.validation_exception_reason.ValidationExceptionReason"
    """<p>The reason that validation failed. The following values are valid:</p> <ul> <li> <p> <code>CANNOT_PARSE</code> – The request body couldn't be parsed, or a value isn't of the expected type.</p> </li> <li> <p> <code>FIELD_VALIDATION_FAILED</code> – One or more members failed validation. <code>fieldList</code> names them.</p> </li> <li> <p> <code>INVALID_PAGINATION_TOKEN</code> – The <code>nextToken</code> is malformed or expired, or doesn't match the original request. Start again from the first page.</p> </li> <li> <p> <code>UNSUPPORTED_ACTION</code> – The request is well formed, but the action isn't supported for your account, Region, or resource.</p> </li> <li> <p> <code>OTHER</code> – The request isn't valid for another reason.</p> </li> </ul>"""
    field_list: NotRequired[
        "capo_payments.types.validation_exception_field_list.ValidationExceptionFieldList"
    ]
    """<p>The request members that failed validation. This member is populated when <code>reason</code> is <code>FIELD_VALIDATION_FAILED</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ValidationException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    import capo_payments.types.validation_exception_reason

    out["reason"] = (
        capo_payments.types.validation_exception_reason.serialize_aws_json_1_0(
            value["reason"]
        )
    )
    if "field_list" in value:
        import capo_payments.types.validation_exception_field_list

        out["fieldList"] = (
            capo_payments.types.validation_exception_field_list.serialize_aws_json_1_0(
                value["field_list"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_payments.types.validation_exception_reason

        out["reason"] = (
            capo_payments.types.validation_exception_reason.deserialize_aws_json_1_0(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_payments.types.validation_exception_reason.ValidationExceptionReason",
            "",
        )
    if data.get("fieldList") is not None:
        import capo_payments.types.validation_exception_field_list

        out["field_list"] = (
            capo_payments.types.validation_exception_field_list.deserialize_aws_json_1_0(
                data["fieldList"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.payments#ValidationException``."""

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
