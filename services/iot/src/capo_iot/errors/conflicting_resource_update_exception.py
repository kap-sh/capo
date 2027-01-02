"""Generated from Smithy shape ``com.amazonaws.iot#ConflictingResourceUpdateException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iot.errors import ServiceError

if TYPE_CHECKING:
    import capo_iot.types.error_message2


class ConflictingResourceUpdateException_(TypedDict, closed=True):
    message: NotRequired["capo_iot.types.error_message2.ErrorMessage2"]
    """<p>The message for the exception.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConflictingResourceUpdateException_:
    out: ConflictingResourceUpdateException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ConflictingResourceUpdateException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iot#ConflictingResourceUpdateException``."""

    code: str | None = "ConflictingResourceUpdateException"

    def __init__(
        self,
        data: ConflictingResourceUpdateException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ConflictingResourceUpdateException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConflictingResourceUpdateException":
        return cls(_deserialize_json(data), message, response=response)
