"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GitConnectionDisconnectedException``."""

import zapros
from typing_extensions import TypedDict

from capo_amplifygen3.errors import ServiceError


class GitConnectionDisconnectedException_(TypedDict, closed=True):
    message: "str"
    """<p>A message that describes the error.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GitConnectionDisconnectedException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> GitConnectionDisconnectedException_:
    out: GitConnectionDisconnectedException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class GitConnectionDisconnectedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.amplifygen3#GitConnectionDisconnectedException``."""

    code: str | None = "GitConnectionDisconnectedException"

    def __init__(
        self,
        data: GitConnectionDisconnectedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="GitConnectionDisconnectedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "GitConnectionDisconnectedException":
        return cls(deserialize_json(data), message, response=response)
