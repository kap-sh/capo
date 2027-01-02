"""Generated from Smithy shape ``com.amazonaws.workmailmessageflow#InvalidContentLocation``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_workmailmessageflow.errors import ServiceError

if TYPE_CHECKING:
    import capo_workmailmessageflow.types.error_message


class InvalidContentLocation_(TypedDict, closed=True):
    message: NotRequired["capo_workmailmessageflow.types.error_message.errorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidContentLocation_:
    out: InvalidContentLocation_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class InvalidContentLocation(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.workmailmessageflow#InvalidContentLocation``."""

    code: str | None = "InvalidContentLocation"

    def __init__(
        self,
        data: InvalidContentLocation_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidContentLocation",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidContentLocation":
        return cls(_deserialize_json(data), message, response=response)
