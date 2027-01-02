"""Generated from Smithy shape ``com.amazonaws.ram#ResourceShareInvitationExpiredException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_ram.errors import ServiceError

if TYPE_CHECKING:
    import capo_ram.types.string


class ResourceShareInvitationExpiredException_(TypedDict, closed=True):
    message: "capo_ram.types.string.String"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceShareInvitationExpiredException_:
    out: ResourceShareInvitationExpiredException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class ResourceShareInvitationExpiredException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.ram#ResourceShareInvitationExpiredException``."""

    code: str | None = "ResourceShareInvitationExpiredException"

    def __init__(
        self,
        data: ResourceShareInvitationExpiredException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ResourceShareInvitationExpiredException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ResourceShareInvitationExpiredException":
        return cls(_deserialize_json(data), message, response=response)
