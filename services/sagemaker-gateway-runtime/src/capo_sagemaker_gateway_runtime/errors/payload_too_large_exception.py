"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#PayloadTooLargeException``."""

import zapros
from typing_extensions import TypedDict

from capo_sagemaker_gateway_runtime.errors import ServiceError


class PayloadTooLargeException_(TypedDict, closed=True):
    message: "str"
    """A description of the error. It starts with `Global Inference Gateway: `, because the Global Inference Gateway returns this error itself."""


# --- restJson1 ser/de ---
def serialize_json(value: PayloadTooLargeException_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    return out


def deserialize_json(data: dict) -> PayloadTooLargeException_:
    out: PayloadTooLargeException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


class PayloadTooLargeException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sagemakergatewayruntime#PayloadTooLargeException``."""

    code: str | None = "PayloadTooLargeException"

    def __init__(
        self,
        data: PayloadTooLargeException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="PayloadTooLargeException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "PayloadTooLargeException":
        return cls(deserialize_json(data), message, response=response)
