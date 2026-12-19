"""Generated from Smithy shape ``com.amazonaws.coda#ResourceNotFoundException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_coda.errors import ServiceError

if TYPE_CHECKING:
    import capo_coda.types.error_message
    import capo_coda.types.resource_type


class ResourceNotFoundException_(TypedDict, closed=True):
    message: "capo_coda.types.error_message.errorMessage"
    """<p>The error description.</p>"""
    resource_id: NotRequired["str"]
    """<p>The ARN of the resource that was not found. This member is present only when the error identifies a resource.</p>"""
    resource_type: NotRequired["capo_coda.types.resource_type.ResourceType"]
    """<p>The type of the resource that was not found.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ResourceNotFoundException_) -> dict:
    out: dict = {}
    out["Message"] = value["message"]
    if "resource_id" in value:
        out["ResourceId"] = value["resource_id"]
    if "resource_type" in value:
        import capo_coda.types.resource_type

        out["ResourceType"] = capo_coda.types.resource_type.serialize_aws_json_1_0(
            value["resource_type"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ResourceNotFoundException_:
    out: ResourceNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        import capo_coda.types.resource_type

        out["resource_type"] = capo_coda.types.resource_type.deserialize_aws_json_1_0(
            data["ResourceType"]
        )
    return out


class ResourceNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.coda#ResourceNotFoundException``."""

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
    def from_aws_json_1_0(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ResourceNotFoundException":
        return cls(deserialize_aws_json_1_0(data), message, response=response)
