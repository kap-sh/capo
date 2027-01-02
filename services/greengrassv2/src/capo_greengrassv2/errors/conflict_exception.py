"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_greengrassv2.errors import ServiceError

if TYPE_CHECKING:
    import capo_greengrassv2.types.string


class ConflictException_(TypedDict, closed=True):
    message: "capo_greengrassv2.types.string.String"
    resource_id: "capo_greengrassv2.types.string.String"
    """<p>The ID of the resource that conflicts with the request.</p>"""
    resource_type: "capo_greengrassv2.types.string.String"
    """<p>The type of the resource that conflicts with the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConflictException_:
    out: ConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    else:
        out["resource_id"] = ""
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    else:
        out["resource_type"] = ""
    return out


class ConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.greengrassv2#ConflictException``."""

    code: str | None = "ConflictException"

    def __init__(
        self,
        data: ConflictException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ConflictException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConflictException":
        return cls(_deserialize_json(data), message, response=response)
