"""Generated from Smithy shape ``com.amazonaws.rum#PolicyNotFoundException``."""

import zapros
from typing_extensions import TypedDict

from capo_rum.errors import ServiceError


class PolicyNotFoundException_(TypedDict, closed=True):
    message: "str"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyNotFoundException_:
    out: PolicyNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class PolicyNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.rum#PolicyNotFoundException``."""

    code: str | None = "PolicyNotFoundException"

    def __init__(
        self,
        data: PolicyNotFoundException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="PolicyNotFoundException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "PolicyNotFoundException":
        return cls(_deserialize_json(data), message, response=response)
