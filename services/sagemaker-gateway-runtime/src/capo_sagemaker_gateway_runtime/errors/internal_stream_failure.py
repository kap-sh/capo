"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#InternalStreamFailure``."""

import json

import zapros
from typing_extensions import TypedDict

from capo_sagemaker_gateway_runtime._protocol.eventstream import Message
from capo_sagemaker_gateway_runtime.errors import ServiceError


class InternalStreamFailure_(TypedDict, closed=True):
    message: "str"
    """A description of the failure. It starts with `Global Inference Gateway: ` or `inference gateway: `, which says where the failure came from."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InternalStreamFailure_:
    out: InternalStreamFailure_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


class InternalStreamFailure(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sagemakergatewayruntime#InternalStreamFailure``."""

    code: str | None = "InternalStreamFailure"

    def __init__(
        self,
        data: InternalStreamFailure_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="InternalStreamFailure",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InternalStreamFailure":
        return cls(_deserialize_json(data), message, response=response)


def _deserialize_event_json(message: Message) -> InternalStreamFailure_:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: InternalStreamFailure_ = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
