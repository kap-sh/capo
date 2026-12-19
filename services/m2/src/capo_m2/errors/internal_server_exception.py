"""Generated from Smithy shape ``com.amazonaws.m2#InternalServerException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_m2.errors import ServiceError

if TYPE_CHECKING:
    import capo_m2.types.integer


class InternalServerException_(TypedDict, closed=True):
    message: "str"
    retry_after_seconds: "capo_m2.types.integer.Integer"
    """<p>The number of seconds to wait before retrying the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: InternalServerException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> InternalServerException_:
    out: InternalServerException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class InternalServerException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.m2#InternalServerException``."""

    code: str | None = "InternalServerException"

    def __init__(
        self,
        data: InternalServerException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=True,
            code="InternalServerException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InternalServerException":
        out = deserialize_json(data)
        if "Retry-After" in response.headers:
            try:
                out["retry_after_seconds"] = int(response.headers["Retry-After"])
            except (ValueError, TypeError):
                out["retry_after_seconds"] = 0
        else:
            out["retry_after_seconds"] = 0
        return cls(out, message, response=response)
