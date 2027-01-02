"""Generated from Smithy shape ``com.amazonaws.workdocs#IllegalUserStateException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_workdocs.errors import ServiceError

if TYPE_CHECKING:
    import capo_workdocs.types.error_message_type


class IllegalUserStateException_(TypedDict, closed=True):
    message: NotRequired["capo_workdocs.types.error_message_type.ErrorMessageType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IllegalUserStateException_:
    out: IllegalUserStateException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class IllegalUserStateException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.workdocs#IllegalUserStateException``."""

    code: str | None = "IllegalUserStateException"

    def __init__(
        self,
        data: IllegalUserStateException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="IllegalUserStateException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "IllegalUserStateException":
        return cls(_deserialize_json(data), message, response=response)
