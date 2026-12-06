"""Generated from Smithy shape ``com.amazonaws.networkmanager#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_networkmanager.errors import ServiceError

if TYPE_CHECKING:
    import capo_networkmanager.types.error_reason_code
    import capo_networkmanager.types.server_side_string
    import capo_networkmanager.types.validation_exception_field_list
    import capo_networkmanager.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    message: "capo_networkmanager.types.server_side_string.ServerSideString"
    reason: NotRequired[
        "capo_networkmanager.types.validation_exception_reason.ValidationExceptionReason"
    ]
    """<p>The reason for the error.</p>"""
    fields: NotRequired[
        "capo_networkmanager.types.validation_exception_field_list.ValidationExceptionFieldList"
    ]
    """<p>The fields that caused the error, if applicable.</p>"""
    reason_code: NotRequired[
        "capo_networkmanager.types.error_reason_code.ErrorReasonCode"
    ]
    """<p>A prerequisite that you must complete before you retry the request. Only the network scope operations return this value. Branch on this value rather than on <code>Message</code>. These are the same codes that a network scope and a network scope principal carry in <code>StateReason</code>, so a prerequisite that is missing when you make the request and one that is found to be missing later are reported the same way.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ValidationException_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    if "reason" in value:
        import capo_networkmanager.types.validation_exception_reason

        out["Reason"] = (
            capo_networkmanager.types.validation_exception_reason.serialize_json(
                value["reason"]
            )
        )
    if "fields" in value:
        import capo_networkmanager.types.validation_exception_field_list

        out["Fields"] = (
            capo_networkmanager.types.validation_exception_field_list.serialize_json(
                value["fields"]
            )
        )
    if "reason_code" in value:
        import capo_networkmanager.types.error_reason_code

        out["ReasonCode"] = capo_networkmanager.types.error_reason_code.serialize_json(
            value["reason_code"]
        )
    return out


def deserialize_json(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("Reason") is not None:
        import capo_networkmanager.types.validation_exception_reason

        out["reason"] = (
            capo_networkmanager.types.validation_exception_reason.deserialize_json(
                data["Reason"]
            )
        )
    if data.get("Fields") is not None:
        import capo_networkmanager.types.validation_exception_field_list

        out["fields"] = (
            capo_networkmanager.types.validation_exception_field_list.deserialize_json(
                data["Fields"]
            )
        )
    if data.get("ReasonCode") is not None:
        import capo_networkmanager.types.error_reason_code

        out["reason_code"] = (
            capo_networkmanager.types.error_reason_code.deserialize_json(
                data["ReasonCode"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.networkmanager#ValidationException``."""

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
