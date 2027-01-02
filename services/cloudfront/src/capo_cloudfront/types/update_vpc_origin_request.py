"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateVpcOriginRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string
    import capo_cloudfront.types.vpc_origin_endpoint_config


class UpdateVpcOriginRequest(TypedDict, closed=True):
    vpc_origin_endpoint_config: (
        "capo_cloudfront.types.vpc_origin_endpoint_config.VpcOriginEndpointConfig"
    )
    """<p>The VPC origin endpoint configuration.</p>"""
    id: "capo_cloudfront.types.string.string"
    """<p>The VPC origin ID.</p>"""
    if_match: "capo_cloudfront.types.string.string"
    """<p>The VPC origin to update, if a match occurs.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: UpdateVpcOriginRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.vpc_origin_endpoint_config

    capo_cloudfront.types.vpc_origin_endpoint_config._serialize_xml(
        value["vpc_origin_endpoint_config"], el, "VpcOriginEndpointConfig"
    )
