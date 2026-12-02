"""Generated from Smithy shape ``com.amazonaws.route53#ListHealthChecksBySourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.health_checks
    import capo_route_53.types.page_marker
    import capo_route_53.types.page_truncated


class ListHealthChecksBySourceResponse(TypedDict, closed=True):
    health_checks: "capo_route_53.types.health_checks.HealthChecks"
    """<p>A complex type that contains one <code>HealthCheck</code> element for each health check that uses the specified health check source.</p>"""
    marker: NotRequired["capo_route_53.types.page_marker.PageMarker"]
    """<p>The value that you specified for the <code>marker</code> parameter in the call to <code>ListHealthChecksBySource</code> that produced the current response. This value is present for the second and subsequent calls to <code>ListHealthChecksBySource</code>.</p>"""
    is_truncated: "capo_route_53.types.page_truncated.PageTruncated"
    """<p>Specifies whether there are more health checks to list. If the value is <code>true</code>, specify the <code>NextMarker</code> value for <code>marker</code> to get the next group of health checks.</p>"""
    next_marker: NotRequired["capo_route_53.types.page_marker.PageMarker"]
    """<p>The identifier of the first health check in the next group of health checks. If <code>IsTruncated</code> is <code>true</code>, specify this value in the <code>marker</code> parameter of another <code>ListHealthChecksBySource</code> request.</p>"""
    max_items: "int"
    """<p>The value that you specified for the <code>maxitems</code> parameter in the call to <code>ListHealthChecksBySource</code> that produced the current response.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListHealthChecksBySourceResponse, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_route_53.types.health_checks

    capo_route_53.types.health_checks.serialize_xml(
        value["health_checks"], el, "HealthChecks"
    )
    if "marker" in value:
        SubElement(el, "Marker").text = str(value["marker"])
    SubElement(el, "IsTruncated").text = (
        "true" if value.get("is_truncated", False) else "false"
    )
    if "next_marker" in value:
        SubElement(el, "NextMarker").text = str(value["next_marker"])
    SubElement(el, "MaxItems").text = str(value["max_items"])


def deserialize_xml(el: Element) -> ListHealthChecksBySourceResponse:
    out: ListHealthChecksBySourceResponse = {}  # type: ignore[typeddict-item]
    child_health_checks = el.find("HealthChecks")
    if child_health_checks is not None:
        import capo_route_53.types.health_checks

        out["health_checks"] = capo_route_53.types.health_checks.deserialize_xml(
            child_health_checks
        )
    else:
        out["health_checks"] = []
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_is_truncated = el.find("IsTruncated")
    if child_is_truncated is not None:
        out["is_truncated"] = (child_is_truncated.text or "").lower() == "true"
    else:
        out["is_truncated"] = False
    child_next_marker = el.find("NextMarker")
    if child_next_marker is not None:
        out["next_marker"] = str(child_next_marker.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    else:
        out["max_items"] = 0
    return out
