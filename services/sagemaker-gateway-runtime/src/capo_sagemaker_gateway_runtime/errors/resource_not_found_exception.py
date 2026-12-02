"""Generated from Smithy shape ``com.amazonaws.sagemakergatewayruntime#ResourceNotFoundException``."""

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_sagemaker_gateway_runtime.errors import ServiceError


class ResourceNotFoundException_(TypedDict, closed=True):
    message: "str"
    """A description of the error. It starts with a prefix such as `Global Inference Gateway: ` or `inference gateway: ` that says where the error came from."""
    resource_id: NotRequired["str"]
    """The ID of the resource that was not found: the gateway ID, or the model name."""
    resource_type: NotRequired["str"]
    """The kind of resource that was not found: the gateway, or the model."""


# --- restJson1 ser/de ---
def serialize_json(value: ResourceNotFoundException_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    if "resource_id" in value:
        out["ResourceId"] = value["resource_id"]
    if "resource_type" in value:
        out["ResourceType"] = value["resource_type"]
    return out


def deserialize_json(data: dict) -> ResourceNotFoundException_:
    out: ResourceNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    return out


class ResourceNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sagemakergatewayruntime#ResourceNotFoundException``."""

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
