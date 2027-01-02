"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_marketplace_agreement.errors import ServiceError

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.exception_message
    import capo_marketplace_agreement.types.request_id
    import capo_marketplace_agreement.types.validation_exception_field_list
    import capo_marketplace_agreement.types.validation_exception_reason


class ValidationException_(TypedDict, closed=True):
    request_id: NotRequired["capo_marketplace_agreement.types.request_id.RequestId"]
    """<p>The unique identifier associated with the error.</p>"""
    message: NotRequired[
        "capo_marketplace_agreement.types.exception_message.ExceptionMessage"
    ]
    """<p>Description of the error.</p>"""
    reason: NotRequired[
        "capo_marketplace_agreement.types.validation_exception_reason.ValidationExceptionReason"
    ]
    """<p>The reason associated with the error.</p>"""
    fields: NotRequired[
        "capo_marketplace_agreement.types.validation_exception_field_list.ValidationExceptionFieldList"
    ]
    """<p>The fields associated with the error.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("reason") is not None:
        import capo_marketplace_agreement.types.validation_exception_reason

        out["reason"] = (
            capo_marketplace_agreement.types.validation_exception_reason._deserialize_aws_json_1_0(
                data["reason"]
            )
        )
    if data.get("fields") is not None:
        import capo_marketplace_agreement.types.validation_exception_field_list

        out["fields"] = (
            capo_marketplace_agreement.types.validation_exception_field_list._deserialize_aws_json_1_0(
                data["fields"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("reason") is not None:
        import capo_marketplace_agreement.types.validation_exception_reason

        out["reason"] = (
            capo_marketplace_agreement.types.validation_exception_reason._deserialize_cbor(
                data["reason"]
            )
        )
    if data.get("fields") is not None:
        import capo_marketplace_agreement.types.validation_exception_field_list

        out["fields"] = (
            capo_marketplace_agreement.types.validation_exception_field_list._deserialize_cbor(
                data["fields"]
            )
        )
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.marketplaceagreement#ValidationException``."""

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

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(_deserialize_cbor(data), message, response=response)
