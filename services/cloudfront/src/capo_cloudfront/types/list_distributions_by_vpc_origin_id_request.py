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
def _serialize_xml(
    value: ListDistributionsByVpcOriginIdRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
