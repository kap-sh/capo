"""Generated from Smithy shape ``com.amazonaws.route53#LinkedService``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.resource_description
    import capo_route_53.types.service_principal


class LinkedService(TypedDict, closed=True):
    service_principal: NotRequired[
        "capo_route_53.types.service_principal.ServicePrincipal"
    ]
    """<p>If the health check or hosted zone was created by another service, the service that created the resource. When a resource is created by another service, you can't edit or delete it using Amazon Route 53. </p>"""
    description: NotRequired[
        "capo_route_53.types.resource_description.ResourceDescription"
    ]
    """<p>If the health check or hosted zone was created by another service, an optional description that can be provided by the other service. When a resource is created by another service, you can't edit or delete it using Amazon Route 53. </p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> LinkedService:
    out: LinkedService = {}  # type: ignore[typeddict-item]
    child_service_principal = el.find("ServicePrincipal")
    if child_service_principal is not None:
        out["service_principal"] = str(child_service_principal.text or "")
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    return out
