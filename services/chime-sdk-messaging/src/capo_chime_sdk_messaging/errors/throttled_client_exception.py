"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ThrottledClientException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_chime_sdk_messaging.errors import ServiceError

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.error_code
    import capo_chime_sdk_messaging.types.string


class ThrottledClientException_(TypedDict, closed=True):
    code: NotRequired["capo_chime_sdk_messaging.types.error_code.ErrorCode"]
    message: NotRequired["capo_chime_sdk_messaging.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThrottledClientException_:
    out: ThrottledClientException_ = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_chime_sdk_messaging.types.error_code

        out["code"] = capo_chime_sdk_messaging.types.error_code._deserialize_json(
            data["Code"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class ThrottledClientException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.chimesdkmessaging#ThrottledClientException``."""

    code: str | None = "ThrottledClientException"

    def __init__(
        self,
        data: ThrottledClientException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ThrottledClientException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ThrottledClientException":
        return cls(_deserialize_json(data), message, response=response)
