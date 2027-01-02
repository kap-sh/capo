"""Generated from Smithy shape ``com.amazonaws.iot#ResourceRegistrationFailureException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iot.errors import ServiceError

if TYPE_CHECKING:
    import capo_iot.types.error_message2


class ResourceRegistrationFailureException_(TypedDict, closed=True):
    message: NotRequired["capo_iot.types.error_message2.ErrorMessage2"]
    """<p>The message for the exception.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceRegistrationFailureException_:
    out: ResourceRegistrationFailureException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ResourceRegistrationFailureException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iot#ResourceRegistrationFailureException``."""

    code: str | None = "ResourceRegistrationFailureException"

    def __init__(
        self,
        data: ResourceRegistrationFailureException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ResourceRegistrationFailureException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ResourceRegistrationFailureException":
        return cls(_deserialize_json(data), message, response=response)
