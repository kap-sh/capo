"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateOriginAccessControlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.origin_access_control_config


class CreateOriginAccessControlRequest(TypedDict, closed=True):
    origin_access_control_config: (
        "capo_cloudfront.types.origin_access_control_config.OriginAccessControlConfig"
    )
    """<p>Contains the origin access control.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateOriginAccessControlRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.origin_access_control_config

    capo_cloudfront.types.origin_access_control_config._serialize_xml(
        value["origin_access_control_config"], el, "OriginAccessControlConfig"
    )
