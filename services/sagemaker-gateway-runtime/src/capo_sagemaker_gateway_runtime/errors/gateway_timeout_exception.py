"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#GatewayTimeoutException``."""

import zapros
from typing_extensions import TypedDict

from capo_sagemaker_gateway_runtime.errors import ServiceError


class GatewayTimeoutException_(TypedDict, closed=True):
    message: "str"
    """A description of the error. It starts with a prefix such as `Global Inference Gateway: ` or `inference gateway: ` that says where the error came from."""


# --- restJson1 ser/de ---
def serialize_json(value: GatewayTimeoutException_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    return out


def deserialize_json(data: dict) -> GatewayTimeoutException_:
    out: GatewayTimeoutException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


class GatewayTimeoutException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sagemakergatewayruntime#GatewayTimeoutException``."""

    code: str | None = "GatewayTimeoutException"

    def __init__(
        self,
        data: GatewayTimeoutException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="GatewayTimeoutException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "GatewayTimeoutException":
        return cls(deserialize_json(data), message, response=response)
