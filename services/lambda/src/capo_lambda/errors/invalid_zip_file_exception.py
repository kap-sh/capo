"""Generated from Smithy shape ``com.amazonaws.lambda#InvalidZipFileException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_lambda.errors import ServiceError

if TYPE_CHECKING:
    import capo_lambda.types.string


class InvalidZipFileException_(TypedDict, closed=True):
    type: NotRequired["capo_lambda.types.string.String"]
    message: NotRequired["capo_lambda.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidZipFileException_:
    out: InvalidZipFileException_ = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class InvalidZipFileException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.lambda#InvalidZipFileException``."""

    code: str | None = "InvalidZipFileException"

    def __init__(
        self,
        data: InvalidZipFileException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidZipFileException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidZipFileException":
        return cls(_deserialize_json(data), message, response=response)
