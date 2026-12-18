"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdatePublicKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement
from capo_cloudfront.errors import DeserializationError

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
def serialize_xml(value: UpdatePublicKeyRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.public_key_config

    capo_cloudfront.types.public_key_config.serialize_xml(
        value["public_key_config"], el, "PublicKeyConfig"
    )


def deserialize_xml(el: Element) -> UpdatePublicKeyRequest:
    out: UpdatePublicKeyRequest = {}  # type: ignore[typeddict-item]
    child_public_key_config = el.find("PublicKeyConfig")
    if child_public_key_config is not None:
        import capo_cloudfront.types.public_key_config

        out["public_key_config"] = (
            capo_cloudfront.types.public_key_config.deserialize_xml(
                child_public_key_config
            )
        )
    else:
        raise DeserializationError("UpdatePublicKeyRequest.public_key_config required")
    child_id = el.find("Id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    else:
        out["id"] = ""
    return out
