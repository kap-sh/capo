"""Generated from Smithy shape ``com.amazonaws.route53#DeleteHealthCheckRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.health_check_id


class DeleteHealthCheckRequest(TypedDict, closed=True):
    health_check_id: "capo_route_53.types.health_check_id.HealthCheckId"
    """<p>The ID of the health check that you want to delete.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: DeleteHealthCheckRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> DeleteHealthCheckRequest:
    out: DeleteHealthCheckRequest = {}  # type: ignore[typeddict-item]
    child_health_check_id = el.find("HealthCheckId")
    if child_health_check_id is not None:
        out["health_check_id"] = str(child_health_check_id.text or "")
    else:
        out["health_check_id"] = ""
    return out
