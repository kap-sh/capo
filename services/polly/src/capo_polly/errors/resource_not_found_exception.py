"""Generated from Smithy shape ``com.amazonaws.polly#ResourceNotFoundException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_polly.errors import ServiceError

if TYPE_CHECKING:
    import capo_polly.types.error_message
    import capo_polly.types.resource_id
    import capo_polly.types.resource_type


class ResourceNotFoundException_(TypedDict, closed=True):
    message: "capo_polly.types.error_message.ErrorMessage"
    resource_id: "capo_polly.types.resource_id.ResourceId"
    """<p>The identifier of the resource that wasn't found.</p>"""
    resource_type: "capo_polly.types.resource_type.ResourceType"
    """<p>The type of the resource that wasn't found.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceNotFoundException_:
    out: ResourceNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    else:
        out["resource_id"] = ""
    if data.get("resourceType") is not None:
        import capo_polly.types.resource_type

        out["resource_type"] = capo_polly.types.resource_type._deserialize_json(
            data["resourceType"]
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_polly.types.resource_type.ResourceType", ""
        )
    return out


class ResourceNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.polly#ResourceNotFoundException``."""

    code: str | None = "ResourceNotFoundException"

    def __init__(
        self,
        data: ResourceNotFoundException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ResourceNotFoundException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ResourceNotFoundException":
        return cls(_deserialize_json(data), message, response=response)
