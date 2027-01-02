"""Generated from Smithy shape ``com.amazonaws.lambda#ModeNotSupportedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lambda.errors import ServiceError

if TYPE_CHECKING:
    import capo_lambda.types.string


class ModeNotSupportedException_(TypedDict, closed=True):
    type: NotRequired["capo_lambda.types.string.String"]
    """<p>The exception type.</p>"""
    message: NotRequired["capo_lambda.types.string.String"]
    """<p>The exception message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ModeNotSupportedException_:
    out: ModeNotSupportedException_ = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ModeNotSupportedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lambda#ModeNotSupportedException``."""

    code: str | None = "ModeNotSupportedException"

    def __init__(
        self,
        data: ModeNotSupportedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ModeNotSupportedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ModeNotSupportedException":
        return cls(_deserialize_json(data), message, response=response)
