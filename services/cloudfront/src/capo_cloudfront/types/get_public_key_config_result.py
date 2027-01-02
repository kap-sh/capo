"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetPublicKeyConfigResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.public_key_config
    import capo_cloudfront.types.string


class GetPublicKeyConfigResult(TypedDict, closed=True):
    public_key_config: NotRequired[
        "capo_cloudfront.types.public_key_config.PublicKeyConfig"
    ]
    """<p>A public key configuration.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The identifier for this version of the public key configuration.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetPublicKeyConfigResult:
    out: GetPublicKeyConfigResult = {}  # type: ignore[typeddict-item]
    child_public_key_config = el.find("PublicKeyConfig")
    if child_public_key_config is not None:
        import capo_cloudfront.types.public_key_config

        out["public_key_config"] = (
            capo_cloudfront.types.public_key_config._deserialize_xml(
                child_public_key_config
            )
        )
    return out
