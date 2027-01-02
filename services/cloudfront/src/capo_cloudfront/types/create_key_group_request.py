"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateKeyGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.key_group_config


class CreateKeyGroupRequest(TypedDict, closed=True):
    key_group_config: "capo_cloudfront.types.key_group_config.KeyGroupConfig"
    """<p>A key group configuration.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: CreateKeyGroupRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.key_group_config

    capo_cloudfront.types.key_group_config._serialize_xml(
        value["key_group_config"], el, "KeyGroupConfig"
    )
