"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#BadGatewayException``."""

import zapros
from typing_extensions import TypedDict

from capo_sagemaker_gateway_runtime.errors import ServiceError


class BadGatewayException_(TypedDict, closed=True):
    message: "str"
    """A description of the error. It starts with a prefix such as `Global Inference Gateway: ` or `inference gateway: ` that says where the error came from."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BadGatewayException_:
    out: BadGatewayException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


class BadGatewayException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sagemakergatewayruntime#BadGatewayException``."""

    code: str | None = "BadGatewayException"

    def __init__(
        self,
        data: BadGatewayException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="BadGatewayException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "BadGatewayException":
        return cls(_deserialize_json(data), message, response=response)
