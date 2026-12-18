"""Generated from Smithy shape ``com.amazonaws.route53#GetHealthCheckSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.health_check_source_id


class GetHealthCheckSourceRequest(TypedDict, closed=True):
    health_check_source_id: (
        "capo_route_53.types.health_check_source_id.HealthCheckSourceId"
    )
    """<p>The ID of the health check source that you want to get information about.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: GetHealthCheckSourceRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> GetHealthCheckSourceRequest:
    out: GetHealthCheckSourceRequest = {}  # type: ignore[typeddict-item]
    child_health_check_source_id = el.find("HealthCheckSourceId")
    if child_health_check_source_id is not None:
        out["health_check_source_id"] = str(child_health_check_source_id.text or "")
    else:
        out["health_check_source_id"] = ""
    return out
