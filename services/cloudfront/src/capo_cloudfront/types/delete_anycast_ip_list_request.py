"""Generated from Smithy shape ``com.amazonaws.cloudfront#DeleteAnycastIpListRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class DeleteAnycastIpListRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The ID of the Anycast static IP list.</p>"""
    if_match: "capo_cloudfront.types.string.string"
    """<p>The current version (<code>ETag</code> value) of the Anycast static IP list that you are deleting.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DeleteAnycastIpListRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
