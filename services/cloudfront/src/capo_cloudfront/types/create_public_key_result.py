"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreatePublicKeyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.public_key
    import capo_cloudfront.types.string


class CreatePublicKeyResult(TypedDict, closed=True):
    public_key: NotRequired["capo_cloudfront.types.public_key.PublicKey"]
    """<p>The public key.</p>"""
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The URL of the public key.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The identifier for this version of the public key.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreatePublicKeyResult:
    out: CreatePublicKeyResult = {}  # type: ignore[typeddict-item]
    child_public_key = el.find("PublicKey")
    if child_public_key is not None:
        import capo_cloudfront.types.public_key

        out["public_key"] = capo_cloudfront.types.public_key._deserialize_xml(
            child_public_key
        )
    return out
