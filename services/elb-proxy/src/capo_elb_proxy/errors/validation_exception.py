"""Generated from Smithy shape ``com.amazonaws.elbproxy#ValidationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_elb_proxy.errors import ServiceError

if TYPE_CHECKING:
    import capo_elb_proxy.types.validation_exception_message


class ValidationException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_elb_proxy.types.validation_exception_message.ValidationExceptionMessage"
    ]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ValidationException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> ValidationException_:
    out: ValidationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ValidationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.elbproxy#ValidationException``."""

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
