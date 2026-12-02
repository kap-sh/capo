"""Generated from Smithy shape ``com.amazonaws.route53#CreateHealthCheckSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.health_check_source_id
    import capo_route_53.types.health_check_source_status
    import capo_route_53.types.resource_uri


class CreateHealthCheckSourceResponse(TypedDict, closed=True):
    health_check_source_id: (
        "capo_route_53.types.health_check_source_id.HealthCheckSourceId"
    )
    """<p>The ID of the new health check source. Route 53 assigns this ID when it creates the source.</p>"""
    health_check_source_status: (
        "capo_route_53.types.health_check_source_status.HealthCheckSourceStatus"
    )
    """<p>The current status of the health check source. Immediately after you create a health check source, the status is <code>CREATE_PENDING</code>. If the request is a retry with the same <code>CallerReference</code>, the status is the current status of the existing health check source.</p>"""
    location: "capo_route_53.types.resource_uri.ResourceURI"
    """<p>The unique URL representing the new health check source.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: CreateHealthCheckSourceResponse, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "HealthCheckSourceId").text = str(value["health_check_source_id"])
    import capo_route_53.types.health_check_source_status

    capo_route_53.types.health_check_source_status.serialize_xml(
        value["health_check_source_status"], el, "HealthCheckSourceStatus"
    )


def deserialize_xml(el: Element) -> CreateHealthCheckSourceResponse:
    out: CreateHealthCheckSourceResponse = {}  # type: ignore[typeddict-item]
    child_health_check_source_id = el.find("HealthCheckSourceId")
    if child_health_check_source_id is not None:
        out["health_check_source_id"] = str(child_health_check_source_id.text or "")
    else:
        out["health_check_source_id"] = ""
    child_health_check_source_status = el.find("HealthCheckSourceStatus")
    if child_health_check_source_status is not None:
        import capo_route_53.types.health_check_source_status

        out["health_check_source_status"] = (
            capo_route_53.types.health_check_source_status.deserialize_xml(
                child_health_check_source_status
            )
        )
    else:
        import typing

        out["health_check_source_status"] = typing.cast(
            "capo_route_53.types.health_check_source_status.HealthCheckSourceStatus", ""
        )
    return out
