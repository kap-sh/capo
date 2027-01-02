"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetPublicKeyConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetPublicKeyConfigRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The identifier of the public key whose configuration you are getting.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: GetPublicKeyConfigRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)
