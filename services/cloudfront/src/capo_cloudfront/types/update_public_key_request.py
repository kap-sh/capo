"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdatePublicKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.public_key_config
    import capo_cloudfront.types.string


class UpdatePublicKeyRequest(TypedDict, closed=True):
    public_key_config: "capo_cloudfront.types.public_key_config.PublicKeyConfig"
    """<p>A public key configuration.</p>"""
    id: "capo_cloudfront.types.string.string"
    """<p>The identifier of the public key that you are updating.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The value of the <code>ETag</code> header that you received when retrieving the public key to update. For example: <code>E2QWRUHAPOMQZL</code>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: UpdatePublicKeyRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.public_key_config

    capo_cloudfront.types.public_key_config._serialize_xml(
        value["public_key_config"], el, "PublicKeyConfig"
    )
