"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ServiceFailureException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_chime_sdk_messaging.errors import ServiceError

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.error_code
    import capo_chime_sdk_messaging.types.string


class ServiceFailureException_(TypedDict, closed=True):
    code: NotRequired["capo_chime_sdk_messaging.types.error_code.ErrorCode"]
    message: NotRequired["capo_chime_sdk_messaging.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceFailureException_:
    out: ServiceFailureException_ = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_chime_sdk_messaging.types.error_code

        out["code"] = capo_chime_sdk_messaging.types.error_code._deserialize_json(
            data["Code"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class ServiceFailureException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.chimesdkmessaging#ServiceFailureException``."""

    code: str | None = "ServiceFailureException"

    def __init__(
        self,
        data: ServiceFailureException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceFailureException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceFailureException":
        return cls(_deserialize_json(data), message, response=response)
