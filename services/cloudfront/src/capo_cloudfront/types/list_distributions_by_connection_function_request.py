"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListDistributionsByConnectionFunctionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.string


class ListDistributionsByConnectionFunctionRequest(TypedDict, closed=True):
    marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>Use this field when paginating results to indicate where to begin in your list. The response includes items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of <code>NextMarker</code> from the current page's response.</p>"""
    max_items: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>The maximum number of distributions that you want returned in the response.</p>"""
    connection_function_identifier: "capo_cloudfront.types.string.string"
    """<p>The distributions by connection function identifier.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListDistributionsByConnectionFunctionRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListDistributionsByConnectionFunctionRequest:
    out: ListDistributionsByConnectionFunctionRequest = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    child_connection_function_identifier = el.find("ConnectionFunctionIdentifier")
    if child_connection_function_identifier is not None:
        out["connection_function_identifier"] = str(
            child_connection_function_identifier.text or ""
        )
    else:
        out["connection_function_identifier"] = ""
    return out
