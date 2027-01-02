"""Generated from Smithy shape ``com.amazonaws.kinesisvideomedia#ConnectionLimitExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_kinesis_video_media.errors import ServiceError

if TYPE_CHECKING:
    import capo_kinesis_video_media.types.error_message


class ConnectionLimitExceededException_(TypedDict, closed=True):
    message: NotRequired["capo_kinesis_video_media.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectionLimitExceededException_:
    out: ConnectionLimitExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class ConnectionLimitExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.kinesisvideomedia#ConnectionLimitExceededException``."""

    code: str | None = "ConnectionLimitExceededException"

    def __init__(
        self,
        data: ConnectionLimitExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ConnectionLimitExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConnectionLimitExceededException":
        return cls(_deserialize_json(data), message, response=response)
