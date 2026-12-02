"""Generated from Smithy shape ``com.amazonaws.route53#ListHealthCheckSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.health_check_sources
    import capo_route_53.types.page_marker


class ListHealthCheckSourcesResponse(TypedDict, closed=True):
    health_check_sources: "capo_route_53.types.health_check_sources.HealthCheckSources"
    """<p>A complex type that contains one <code>HealthCheckSource</code> element for each health check source that is associated with the current Amazon Web Services account.</p>"""
    next_token: NotRequired["capo_route_53.types.page_marker.PageMarker"]
    """<p>A pagination token. If there are more health check sources to list, specify this value for <code>NextToken</code> in the next request.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListHealthCheckSourcesResponse, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_route_53.types.health_check_sources

    capo_route_53.types.health_check_sources.serialize_xml(
        value["health_check_sources"], el, "HealthCheckSources"
    )
    if "next_token" in value:
        SubElement(el, "NextToken").text = str(value["next_token"])


def deserialize_xml(el: Element) -> ListHealthCheckSourcesResponse:
    out: ListHealthCheckSourcesResponse = {}  # type: ignore[typeddict-item]
    child_health_check_sources = el.find("HealthCheckSources")
    if child_health_check_sources is not None:
        import capo_route_53.types.health_check_sources

        out["health_check_sources"] = (
            capo_route_53.types.health_check_sources.deserialize_xml(
                child_health_check_sources
            )
        )
    else:
        out["health_check_sources"] = []
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
