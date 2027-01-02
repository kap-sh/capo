"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetPublicKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetPublicKeyRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The identifier of the public key you are getting.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: GetPublicKeyRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)
