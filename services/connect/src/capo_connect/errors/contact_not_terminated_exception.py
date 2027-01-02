"""Generated from Smithy shape ``com.amazonaws.connect#ContactNotTerminatedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_connect.errors import ServiceError

if TYPE_CHECKING:
    import capo_connect.types.message


class ContactNotTerminatedException_(TypedDict, closed=True):
    message: NotRequired["capo_connect.types.message.Message"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactNotTerminatedException_:
    out: ContactNotTerminatedException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class ContactNotTerminatedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.connect#ContactNotTerminatedException``."""

    code: str | None = "ContactNotTerminatedException"

    def __init__(
        self,
        data: ContactNotTerminatedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ContactNotTerminatedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ContactNotTerminatedException":
        return cls(_deserialize_json(data), message, response=response)
