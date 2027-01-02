"""Generated from Smithy shape ``com.amazonaws.clouddirectory#UnsupportedIndexTypeException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_clouddirectory.errors import ServiceError

if TYPE_CHECKING:
    import capo_clouddirectory.types.exception_message


class UnsupportedIndexTypeException_(TypedDict, closed=True):
    message: NotRequired["capo_clouddirectory.types.exception_message.ExceptionMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnsupportedIndexTypeException_:
    out: UnsupportedIndexTypeException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class UnsupportedIndexTypeException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.clouddirectory#UnsupportedIndexTypeException``."""

    code: str | None = "UnsupportedIndexTypeException"

    def __init__(
        self,
        data: UnsupportedIndexTypeException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="UnsupportedIndexTypeException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "UnsupportedIndexTypeException":
        return cls(_deserialize_json(data), message, response=response)
