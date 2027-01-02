"""Generated from Smithy shape ``com.amazonaws.cloudfront#ConnectionGroupAssociationFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class ConnectionGroupAssociationFilter(TypedDict, closed=True):
    anycast_ip_list_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The ID of the Anycast static IP list.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ConnectionGroupAssociationFilter, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "anycast_ip_list_id" in value:
        SubElement(el, "AnycastIpListId").text = str(value["anycast_ip_list_id"])
