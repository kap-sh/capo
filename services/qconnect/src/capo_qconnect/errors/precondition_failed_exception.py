"""Generated from Smithy shape ``com.amazonaws.qconnect#PreconditionFailedException``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_qconnect.errors import ServiceError


class PreconditionFailedException_(TypedDict, closed=True):
    message: NotRequired["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PreconditionFailedException_:
    out: PreconditionFailedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class PreconditionFailedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.qconnect#PreconditionFailedException``."""

    code: str | None = "PreconditionFailedException"

    def __init__(
        self,
        data: PreconditionFailedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="PreconditionFailedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "PreconditionFailedException":
        return cls(_deserialize_json(data), message, response=response)
