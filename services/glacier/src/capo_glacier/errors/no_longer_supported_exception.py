"""Generated from Smithy shape ``com.amazonaws.glacier#NoLongerSupportedException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_glacier.errors import ServiceError

if TYPE_CHECKING:
    import capo_glacier.types.string


class NoLongerSupportedException_(TypedDict, closed=True):
    type: NotRequired["capo_glacier.types.string.string"]
    """<p>Client</p>"""
    code: NotRequired["capo_glacier.types.string.string"]
    """<p>400 Bad Request</p>"""
    message: NotRequired["capo_glacier.types.string.string"]
    """<p>This API is no longer supported for new accounts. Please use Amazon S3 Glacier storage classes instead.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NoLongerSupportedException_:
    out: NoLongerSupportedException_ = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class NoLongerSupportedException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.glacier#NoLongerSupportedException``."""

    code: str | None = "NoLongerSupportedException"

    def __init__(
        self,
        data: NoLongerSupportedException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="NoLongerSupportedException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "NoLongerSupportedException":
        return cls(_deserialize_json(data), message, response=response)
