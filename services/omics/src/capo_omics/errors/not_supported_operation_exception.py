"""Generated from Smithy shape ``com.amazonaws.omics#NotSupportedOperationException``."""

import zapros
from typing_extensions import TypedDict

from capo_omics.errors import ServiceError


class NotSupportedOperationException_(TypedDict, closed=True):
    message: "str"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NotSupportedOperationException_:
    out: NotSupportedOperationException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class NotSupportedOperationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.omics#NotSupportedOperationException``."""

    code: str | None = "NotSupportedOperationException"

    def __init__(
        self,
        data: NotSupportedOperationException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="NotSupportedOperationException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "NotSupportedOperationException":
        return cls(_deserialize_json(data), message, response=response)
