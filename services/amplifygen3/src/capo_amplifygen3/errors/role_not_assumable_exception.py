"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RoleNotAssumableException``."""

import zapros
from typing_extensions import TypedDict

from capo_amplifygen3.errors import ServiceError


class RoleNotAssumableException_(TypedDict, closed=True):
    message: "str"
    """<p>A message that describes the error.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RoleNotAssumableException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> RoleNotAssumableException_:
    out: RoleNotAssumableException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class RoleNotAssumableException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.amplifygen3#RoleNotAssumableException``."""

    code: str | None = "RoleNotAssumableException"

    def __init__(
        self,
        data: RoleNotAssumableException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="RoleNotAssumableException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "RoleNotAssumableException":
        return cls(deserialize_json(data), message, response=response)
