"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckObservation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.health_check_region
    import capo_route_53.types.ip_address
    import capo_route_53.types.status_report


class HealthCheckObservation(TypedDict, closed=True):
    region: NotRequired["capo_route_53.types.health_check_region.HealthCheckRegion"]
    """<p>The region of the Amazon Route 53 health checker that provided the status in <code>StatusReport</code>.</p>"""
    ip_address: NotRequired["capo_route_53.types.ip_address.IPAddress"]
    """<p>The IP address of the Amazon Route 53 health checker that provided the failure reason in <code>StatusReport</code>.</p>"""
    status_report: NotRequired["capo_route_53.types.status_report.StatusReport"]
    """<p>A complex type that contains the last failure reason as reported by one Amazon Route 53 health checker and the time of the failed health check.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> HealthCheckObservation:
    out: HealthCheckObservation = {}  # type: ignore[typeddict-item]
    child_region = el.find("Region")
    if child_region is not None:
        import capo_route_53.types.health_check_region

        out["region"] = capo_route_53.types.health_check_region._deserialize_xml(
            child_region
        )
    child_ip_address = el.find("IPAddress")
    if child_ip_address is not None:
        out["ip_address"] = str(child_ip_address.text or "")
    child_status_report = el.find("StatusReport")
    if child_status_report is not None:
        import capo_route_53.types.status_report

        out["status_report"] = capo_route_53.types.status_report._deserialize_xml(
            child_status_report
        )
    return out
