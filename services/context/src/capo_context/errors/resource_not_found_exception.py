"""Generated from Smithy shape ``com.amazonaws.context#ResourceNotFoundException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_context.errors import ServiceError

if TYPE_CHECKING:
    import capo_context.types.resource_type


class ResourceNotFoundException_(TypedDict, closed=True):
    message: "str"
    """<p>A message that describes the error.</p>"""
    resource_id: NotRequired["str"]
    """<p>The ID of the resource that was not found.</p>"""
    resource_type: NotRequired["capo_context.types.resource_type.ResourceType"]
    """<p>The type of the resource that wasn't found.</p> <p>Valid values:</p> <ul> <li> <p> <code>agent-context</code> - An agent context.</p> </li> <li> <p> <code>connection</code> - A connection.</p> </li> <li> <p> <code>curation-policy</code> - A curation policy.</p> </li> <li> <p> <code>evaluation</code> - Reserved for future use.</p> </li> <li> <p> <code>ontology</code> - An ontology.</p> </li> <li> <p> <code>ontology-induction</code> - An ontology induction.</p> </li> <li> <p> <code>resource-policy</code> - A resource-based policy.</p> </li> </ul>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceNotFoundException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "resource_id" in value:
        out["resourceId"] = value["resource_id"]
    if "resource_type" in value:
        import capo_context.types.resource_type

        out["resourceType"] = capo_context.types.resource_type.serialize_cbor(
            value["resource_type"]
        )
    return out


def deserialize_cbor(data: dict) -> ResourceNotFoundException_:
    out: ResourceNotFoundException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceType") is not None:
        import capo_context.types.resource_type

        out["resource_type"] = capo_context.types.resource_type.deserialize_cbor(
            data["resourceType"]
        )
    return out


class ResourceNotFoundException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.context#ResourceNotFoundException``."""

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
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ResourceNotFoundException":
        return cls(deserialize_cbor(data), message, response=response)
