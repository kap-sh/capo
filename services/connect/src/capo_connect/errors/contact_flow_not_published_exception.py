"""Generated from Smithy shape ``com.amazonaws.connect#ContactFlowNotPublishedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_connect.errors import ServiceError

if TYPE_CHECKING:
    import capo_connect.types.message


class ContactFlowNotPublishedException_(TypedDict, closed=True):
    message: NotRequired["capo_connect.types.message.Message"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactFlowNotPublishedException_:
    out: ContactFlowNotPublishedException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class ContactFlowNotPublishedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.connect#ContactFlowNotPublishedException``."""

    code: str | None = "ContactFlowNotPublishedException"

    def __init__(
        self,
        data: ContactFlowNotPublishedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ContactFlowNotPublishedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ContactFlowNotPublishedException":
        return cls(_deserialize_json(data), message, response=response)
