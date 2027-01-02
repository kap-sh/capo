"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#ModelStreamError``."""

import json
from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sagemaker_gateway_runtime._protocol.eventstream import Message
from capo_sagemaker_gateway_runtime.errors import ServiceError

if TYPE_CHECKING:
    import capo_sagemaker_gateway_runtime.types.stream_error_code


class ModelStreamError_(TypedDict, closed=True):
    message: "str"
    """A description of the error."""
    error_code: NotRequired[
        "capo_sagemaker_gateway_runtime.types.stream_error_code.StreamErrorCode"
    ]
    """The error code: `StreamBroken` if the model server's stream broke before it completed, or `ModelInvocationTimeExceeded` if the model exceeded its allowed invocation time."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ModelStreamError_:
    out: ModelStreamError_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("ErrorCode") is not None:
        import capo_sagemaker_gateway_runtime.types.stream_error_code

        out["error_code"] = (
            capo_sagemaker_gateway_runtime.types.stream_error_code._deserialize_json(
                data["ErrorCode"]
            )
        )
    return out


class ModelStreamError(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sagemakergatewayruntime#ModelStreamError``."""

    code: str | None = "ModelStreamError"

    def __init__(
        self,
        data: ModelStreamError_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ModelStreamError",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ModelStreamError":
        return cls(_deserialize_json(data), message, response=response)


def _deserialize_event_json(message: Message) -> ModelStreamError_:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ModelStreamError_ = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
