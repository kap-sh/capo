"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateKeyGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.key_group_config
    import capo_cloudfront.types.string


class UpdateKeyGroupRequest(TypedDict, closed=True):
    key_group_config: "capo_cloudfront.types.key_group_config.KeyGroupConfig"
    """<p>The key group configuration.</p>"""
    id: "capo_cloudfront.types.string.string"
    """<p>The identifier of the key group that you are updating.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version of the key group that you are updating. The version is the key group's <code>ETag</code> value.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: UpdateKeyGroupRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.key_group_config

    capo_cloudfront.types.key_group_config._serialize_xml(
        value["key_group_config"], el, "KeyGroupConfig"
    )
