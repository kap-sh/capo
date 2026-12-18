"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListDistributionsByCachePolicyIdRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.string


class ListDistributionsByCachePolicyIdRequest(TypedDict, closed=True):
    marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>Use this field when paginating results to indicate where to begin in your list of distribution IDs. The response includes distribution IDs in the list that occur after the marker. To get the next page of the list, set this field's value to the value of <code>NextMarker</code> from the current page's response.</p>"""
    max_items: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>The maximum number of distribution IDs that you want in the response.</p>"""
    cache_policy_id: "capo_cloudfront.types.string.string"
    """<p>The ID of the cache policy whose associated distribution IDs you want to list.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListDistributionsByCachePolicyIdRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListDistributionsByCachePolicyIdRequest:
    out: ListDistributionsByCachePolicyIdRequest = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    child_cache_policy_id = el.find("CachePolicyId")
    if child_cache_policy_id is not None:
        out["cache_policy_id"] = str(child_cache_policy_id.text or "")
    else:
        out["cache_policy_id"] = ""
    return out
