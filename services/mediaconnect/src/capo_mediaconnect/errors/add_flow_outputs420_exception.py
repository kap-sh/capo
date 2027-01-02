"""Generated from Smithy shape ``com.amazonaws.mediaconnect#AddFlowOutputs420Exception``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_mediaconnect.errors import ServiceError


class AddFlowOutputs420Exception_(TypedDict, closed=True):
    message: NotRequired["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddFlowOutputs420Exception_:
    out: AddFlowOutputs420Exception_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class AddFlowOutputs420Exception(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.mediaconnect#AddFlowOutputs420Exception``."""

    code: str | None = "AddFlowOutputs420Exception"

    def __init__(
        self,
        data: AddFlowOutputs420Exception_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="AddFlowOutputs420Exception",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "AddFlowOutputs420Exception":
        return cls(_deserialize_json(data), message, response=response)
