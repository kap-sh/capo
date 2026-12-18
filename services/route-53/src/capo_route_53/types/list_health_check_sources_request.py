"""Generated from Smithy shape ``com.amazonaws.route53#ListHealthCheckSourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.page_marker


class ListHealthCheckSourcesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_route_53.types.page_marker.PageMarker"]
    """<p>The <code>NextToken</code> value from the previous response, if it included one. Specify it to get the next group of health check sources.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of health check sources that you want <code>ListHealthCheckSources</code> to return. Route 53 returns a maximum of 100 health check sources. If you specify a value greater than 100, Route 53 returns only the first 100.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListHealthCheckSourcesRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListHealthCheckSourcesRequest:
    out: ListHealthCheckSourcesRequest = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_max_results = el.find("MaxResults")
    if child_max_results is not None:
        out["max_results"] = int(child_max_results.text or "")
    return out
