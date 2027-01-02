"""Generated from Smithy shape ``com.amazonaws.glacier#MissingParameterValueException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_glacier.errors import ServiceError

if TYPE_CHECKING:
    import capo_glacier.types.string


class MissingParameterValueException_(TypedDict, closed=True):
    type: NotRequired["capo_glacier.types.string.string"]
    """<p>Client.</p>"""
    code: NotRequired["capo_glacier.types.string.string"]
    """<p>400 Bad Request</p>"""
    message: NotRequired["capo_glacier.types.string.string"]
    """<p>Returned if no authentication data is found for the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MissingParameterValueException_:
    out: MissingParameterValueException_ = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class MissingParameterValueException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.glacier#MissingParameterValueException``."""

    code: str | None = "MissingParameterValueException"

    def __init__(
        self,
        data: MissingParameterValueException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="MissingParameterValueException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "MissingParameterValueException":
        return cls(_deserialize_json(data), message, response=response)
