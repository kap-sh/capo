"""Generated from Smithy shape ``com.amazonaws.context#ConflictException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_context.errors import ServiceError

if TYPE_CHECKING:
    import capo_context.types.resource_type


class ConflictException_(TypedDict, closed=True):
    message: "str"
    """<p>A message that describes the error.</p>"""
    resource_id: NotRequired["str"]
    """<p>The ID of the resource that caused the conflict. When several resources caused it, a comma-separated list of their IDs.</p>"""
    resource_type: NotRequired["capo_context.types.resource_type.ResourceType"]
    """<p>The type of the resource that caused the conflict.</p> <p>Valid values:</p> <ul> <li> <p> <code>agent-context</code> - An agent context.</p> </li> <li> <p> <code>connection</code> - A connection.</p> </li> <li> <p> <code>curation-policy</code> - A curation policy.</p> </li> <li> <p> <code>evaluation</code> - Reserved for future use.</p> </li> <li> <p> <code>ontology</code> - An ontology.</p> </li> <li> <p> <code>ontology-induction</code> - An ontology induction.</p> </li> <li> <p> <code>resource-policy</code> - A resource-based policy.</p> </li> </ul>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ConflictException_:
    out: ConflictException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceType") is not None:
        import capo_context.types.resource_type

        out["resource_type"] = capo_context.types.resource_type._deserialize_cbor(
            data["resourceType"]
        )
    return out


class ConflictException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.context#ConflictException``."""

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
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ConflictException":
        return cls(_deserialize_cbor(data), message, response=response)
