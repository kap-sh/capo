"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element
from capo_cloudwatch.errors import ServiceError

if TYPE_CHECKING:
    import capo_cloudwatch.types.validation_exception_message


class ValidationException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_cloudwatch.types.validation_exception_message.ValidationExceptionMessage"
    ]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudwatch#ValidationException``."""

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
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(_deserialize_query(el), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ValidationException":
        return cls(_deserialize_cbor(data), message, response=response)
