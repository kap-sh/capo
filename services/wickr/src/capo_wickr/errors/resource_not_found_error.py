"""Generated from Smithy shape ``com.amazonaws.wickr#ResourceNotFoundError``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_wickr.errors import ServiceError

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class ResourceNotFoundError_(TypedDict, closed=True):
    message: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>A message identifying which resource was not found.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceNotFoundError_:
    out: ResourceNotFoundError_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class ResourceNotFoundError(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.wickr#ResourceNotFoundError``."""

    code: str | None = "ResourceNotFoundError"

    def __init__(
        self,
        data: ResourceNotFoundError_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ResourceNotFoundError",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ResourceNotFoundError":
        return cls(_deserialize_json(data), message, response=response)
