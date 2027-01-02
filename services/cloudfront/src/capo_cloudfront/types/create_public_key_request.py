"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreatePublicKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.public_key_config


class CreatePublicKeyRequest(TypedDict, closed=True):
    public_key_config: "capo_cloudfront.types.public_key_config.PublicKeyConfig"
    """<p>A CloudFront public key configuration.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: CreatePublicKeyRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.public_key_config

    capo_cloudfront.types.public_key_config._serialize_xml(
        value["public_key_config"], el, "PublicKeyConfig"
    )
