"""Generated from Smithy shape ``com.amazonaws.elementalinference#TooManyRequestException``."""

import zapros
from typing_extensions import TypedDict

from capo_elementalinference.errors import ServiceError


class TooManyRequestException_(TypedDict, closed=True):
    message: "str"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TooManyRequestException_:
    out: TooManyRequestException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class TooManyRequestException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.elementalinference#TooManyRequestException``."""

    code: str | None = "TooManyRequestException"

    def __init__(
        self,
        data: TooManyRequestException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=True,
            code="TooManyRequestException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "TooManyRequestException":
        return cls(_deserialize_json(data), message, response=response)
