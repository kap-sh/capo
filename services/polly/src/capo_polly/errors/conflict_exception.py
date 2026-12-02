"""Generated from Smithy shape ``com.amazonaws.polly#ConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_polly.errors import ServiceError

if TYPE_CHECKING:
    import capo_polly.types.error_message
    import capo_polly.types.resource_id
    import capo_polly.types.resource_type


class ConflictException_(TypedDict, closed=True):
    message: "capo_polly.types.error_message.ErrorMessage"
    resource_id: "capo_polly.types.resource_id.ResourceId"
    """<p>The ID of the resource that the request conflicts with.</p>"""
    resource_type: "capo_polly.types.resource_type.ResourceType"
    """<p>The type of the resource that the request conflicts with.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ConflictException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    out["resourceId"] = value["resource_id"]
    import capo_polly.types.resource_type

    out["resourceType"] = capo_polly.types.resource_type.serialize_json(
        value["resource_type"]
    )
    return out


def deserialize_json(data: dict) -> ConflictException_:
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
        import capo_polly.types.resource_type

        out["resource_type"] = capo_polly.types.resource_type.deserialize_json(
            data["resourceType"]
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_polly.types.resource_type.ResourceType", ""
        )
    return out


class ConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.polly#ConflictException``."""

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
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConflictException":
        return cls(deserialize_json(data), message, response=response)
