"""Generated from Smithy shape ``com.amazonaws.context#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_context.errors import ServiceError

if TYPE_CHECKING:
    import capo_context.types.validation_exception_field_list
    import capo_context.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "str"
    """<p>A message that describes the error.</p>"""
    reason: "capo_context.types.validation_exception_reason.ValidationExceptionReason"
    """<p>The reason that the input failed validation. Valid values:</p> <ul> <li> <p> <code>unknownOperation</code> - The operation isn't recognized.</p> </li> <li> <p> <code>cannotParse</code> - The request couldn't be parsed.</p> </li> <li> <p> <code>fieldValidationFailed</code> - One or more fields failed validation. <code>fieldList</code> describes them.</p> </li> <li> <p> <code>other</code> - Another reason. <code>message</code> describes it.</p> </li> </ul>"""
    field_list: NotRequired[
        "capo_context.types.validation_exception_field_list.ValidationExceptionFieldList"
    ]
    """<p>The fields that failed validation, each with a message that describes why.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ValidationException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    import capo_context.types.validation_exception_reason

    out["reason"] = capo_context.types.validation_exception_reason.serialize_cbor(
        value["reason"]
    )
    if "field_list" in value:
        import capo_context.types.validation_exception_field_list

        out["fieldList"] = (
            capo_context.types.validation_exception_field_list.serialize_cbor(
                value["field_list"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_context.types.validation_exception_reason

        out["reason"] = capo_context.types.validation_exception_reason.deserialize_cbor(
            data["reason"]
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_context.types.validation_exception_reason.ValidationExceptionReason",
            "",
        )
    if data.get("fieldList") is not None:
        import capo_context.types.validation_exception_field_list

        out["field_list"] = (
            capo_context.types.validation_exception_field_list.deserialize_cbor(
                data["fieldList"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.context#ValidationException``."""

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
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(deserialize_cbor(data), message, response=response)
