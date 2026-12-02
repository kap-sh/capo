"""Generated from Smithy shape ``com.amazonaws.athena#RangeNotSatisfiableException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_athena.errors import ServiceError

if TYPE_CHECKING:
    import capo_athena.types.error_message


class RangeNotSatisfiableException_(TypedDict, closed=True):
    message: NotRequired["capo_athena.types.error_message.ErrorMessage"]
    """<p>A message describing why the requested range cannot be satisfied.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RangeNotSatisfiableException_) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    return out


def deserialize_json(data: dict) -> RangeNotSatisfiableException_:
    out: RangeNotSatisfiableException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class RangeNotSatisfiableException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.athena#RangeNotSatisfiableException``."""

    code: str | None = "RangeNotSatisfiableException"

    def __init__(
        self,
        data: RangeNotSatisfiableException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="RangeNotSatisfiableException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "RangeNotSatisfiableException":
        return cls(deserialize_json(data), message, response=response)
