"""Generated from Smithy shape ``com.amazonaws.connect#MaximumResultReturnedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_connect.errors import ServiceError

if TYPE_CHECKING:
    import capo_connect.types.message


class MaximumResultReturnedException_(TypedDict, closed=True):
    message: NotRequired["capo_connect.types.message.Message"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MaximumResultReturnedException_:
    out: MaximumResultReturnedException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out


class MaximumResultReturnedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.connect#MaximumResultReturnedException``."""

    code: str | None = "MaximumResultReturnedException"

    def __init__(
        self,
        data: MaximumResultReturnedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="MaximumResultReturnedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "MaximumResultReturnedException":
        return cls(_deserialize_json(data), message, response=response)
