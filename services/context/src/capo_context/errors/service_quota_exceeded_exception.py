"""Generated from Smithy shape ``com.amazonaws.context#ServiceQuotaExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_context.errors import ServiceError

if TYPE_CHECKING:
    import capo_context.types.resource_type


class ServiceQuotaExceededException_(TypedDict, closed=True):
    message: "str"
    """<p>A message that describes the error.</p>"""
    quota_code: NotRequired["str"]
    """<p>The code of the quota that the request would exceed.</p>"""
    service_code: NotRequired["str"]
    """<p>The code of the service that owns the quota.</p>"""
    resource_id: NotRequired["str"]
    """<p>The ID of the resource that the quota applies to.</p>"""
    resource_type: NotRequired["capo_context.types.resource_type.ResourceType"]
    """<p>The type of the resource that the quota applies to.</p> <p>Valid values:</p> <ul> <li> <p> <code>agent-context</code> - An agent context.</p> </li> <li> <p> <code>connection</code> - A connection.</p> </li> <li> <p> <code>curation-policy</code> - A curation policy.</p> </li> <li> <p> <code>evaluation</code> - Reserved for future use.</p> </li> <li> <p> <code>ontology</code> - An ontology.</p> </li> <li> <p> <code>ontology-induction</code> - An ontology induction.</p> </li> <li> <p> <code>resource-policy</code> - A resource-based policy.</p> </li> </ul>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ServiceQuotaExceededException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    if "quota_code" in value:
        out["quotaCode"] = value["quota_code"]
    if "service_code" in value:
        out["serviceCode"] = value["service_code"]
    if "resource_id" in value:
        out["resourceId"] = value["resource_id"]
    if "resource_type" in value:
        import capo_context.types.resource_type

        out["resourceType"] = capo_context.types.resource_type.serialize_cbor(
            value["resource_type"]
        )
    return out


def deserialize_cbor(data: dict) -> ServiceQuotaExceededException_:
    out: ServiceQuotaExceededException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("quotaCode") is not None:
        out["quota_code"] = data["quotaCode"]
    if data.get("serviceCode") is not None:
        out["service_code"] = data["serviceCode"]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceType") is not None:
        import capo_context.types.resource_type

        out["resource_type"] = capo_context.types.resource_type.deserialize_cbor(
            data["resourceType"]
        )
    return out


class ServiceQuotaExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.context#ServiceQuotaExceededException``."""

    code: str | None = "ServiceQuotaExceededException"

    def __init__(
        self,
        data: ServiceQuotaExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ServiceQuotaExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "ServiceQuotaExceededException":
        return cls(deserialize_cbor(data), message, response=response)
