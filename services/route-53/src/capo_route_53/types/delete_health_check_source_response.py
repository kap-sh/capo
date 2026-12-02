"""Generated from Smithy shape ``com.amazonaws.route53#DeleteHealthCheckSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.health_check_source_id
    import capo_route_53.types.health_check_source_status


class DeleteHealthCheckSourceResponse(TypedDict, closed=True):
    health_check_source_id: (
        "capo_route_53.types.health_check_source_id.HealthCheckSourceId"
    )
    """<p>The ID of the health check source that is being deleted.</p>"""
    health_check_source_status: (
        "capo_route_53.types.health_check_source_status.HealthCheckSourceStatus"
    )
    """<p>The status of the health check source after Route 53 accepts the delete request. The value is <code>DELETE_PENDING</code>, or the current status if deletion of the health check source was already in progress.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: DeleteHealthCheckSourceResponse, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "HealthCheckSourceId").text = str(value["health_check_source_id"])
    import capo_route_53.types.health_check_source_status

    capo_route_53.types.health_check_source_status.serialize_xml(
        value["health_check_source_status"], el, "HealthCheckSourceStatus"
    )


def deserialize_xml(el: Element) -> DeleteHealthCheckSourceResponse:
    out: DeleteHealthCheckSourceResponse = {}  # type: ignore[typeddict-item]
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
