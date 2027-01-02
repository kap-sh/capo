"""Generated from Smithy shape ``com.amazonaws.chatbot#UpdateAccountPreferencesException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_chatbot.errors import ServiceError

if TYPE_CHECKING:
    import capo_chatbot.types.error_message


class UpdateAccountPreferencesException_(TypedDict, closed=True):
    message: NotRequired["capo_chatbot.types.error_message.ErrorMessage"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAccountPreferencesException_:
    out: UpdateAccountPreferencesException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class UpdateAccountPreferencesException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.chatbot#UpdateAccountPreferencesException``."""

    code: str | None = "UpdateAccountPreferencesException"

    def __init__(
        self,
        data: UpdateAccountPreferencesException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="UpdateAccountPreferencesException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "UpdateAccountPreferencesException":
        return cls(_deserialize_json(data), message, response=response)
