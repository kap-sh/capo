"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ResourceNotFoundException``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudextensions.errors import ServiceError


class ResourceNotFoundException_(TypedDict, closed=True):
    message: "str"
    """A short summary that is the same for every ResourceNotFoundException. Read resourceType and identifier for the details."""
    resource_type: NotRequired["str"]
    """The type of resource that was not found."""
    identifier: NotRequired["str"]
    """The identifier that was used in the lookup."""


# --- restJson1 ser/de ---
def serialize_json(value: ResourceNotFoundException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "resource_type" in value:
        out["resourceType"] = value["resource_type"]
    if "identifier" in value:
        out["identifier"] = value["identifier"]
    return out


def deserialize_json(data: dict) -> ResourceNotFoundException_:
    out: ResourceNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    return out


class ResourceNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudextensions#ResourceNotFoundException``."""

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
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ResourceNotFoundException":
        return cls(deserialize_json(data), message, response=response)
