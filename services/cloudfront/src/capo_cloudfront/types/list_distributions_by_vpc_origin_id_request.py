"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListDistributionsByVpcOriginIdRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.string


class ListDistributionsByVpcOriginIdRequest(TypedDict, closed=True):
    marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The marker associated with the VPC origin distributions list.</p>"""
    max_items: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>The maximum number of items included in the list.</p>"""
    vpc_origin_id: "capo_cloudfront.types.string.string"
    """<p>The VPC origin ID.</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: ListDistributionsByVpcOriginIdRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListDistributionsByVpcOriginIdRequest:
    out: ListDistributionsByVpcOriginIdRequest = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_max_items = el.find("MaxItems")
    if child_max_items is not None:
        out["max_items"] = int(child_max_items.text or "")
    child_vpc_origin_id = el.find("VpcOriginId")
    if child_vpc_origin_id is not None:
        out["vpc_origin_id"] = str(child_vpc_origin_id.text or "")
    else:
        out["vpc_origin_id"] = ""
    return out
