"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetKeyGroupConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetKeyGroupConfigRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The identifier of the key group whose configuration you are getting. To get the identifier, use <code>ListKeyGroups</code>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: GetKeyGroupConfigRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)
