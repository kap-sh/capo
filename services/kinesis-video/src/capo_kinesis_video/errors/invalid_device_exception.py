"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#InvalidDeviceException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_kinesis_video.errors import ServiceError

if TYPE_CHECKING:
    import capo_kinesis_video.types.error_message


class InvalidDeviceException_(TypedDict, closed=True):
    message: NotRequired["capo_kinesis_video.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidDeviceException_:
    out: InvalidDeviceException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class InvalidDeviceException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.kinesisvideo#InvalidDeviceException``."""

    code: str | None = "InvalidDeviceException"

    def __init__(
        self,
        data: InvalidDeviceException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidDeviceException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidDeviceException":
        return cls(_deserialize_json(data), message, response=response)
