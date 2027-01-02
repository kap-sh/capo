"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ResourceNotFoundException``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import ServiceError


class ResourceNotFoundException_(TypedDict, closed=True):
    message: "str"
    resource_type: NotRequired["str"]
    """The type of the resource that could not be found. Not always present."""
    resource_id: NotRequired["str"]
    """The identifier of the resource that could not be found. Not always present."""
    error_code: NotRequired["str"]
    """The error code associated with the failure."""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResourceNotFoundException_:
    out: ResourceNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    return out


class ResourceNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.cloudwatchomni#ResourceNotFoundException``."""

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
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ResourceNotFoundException":
        return cls(_deserialize_cbor(data), message, response=response)
