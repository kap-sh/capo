"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateVpcOriginRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.tags
    import capo_cloudfront.types.vpc_origin_endpoint_config


class CreateVpcOriginRequest(TypedDict, closed=True):
    vpc_origin_endpoint_config: (
        "capo_cloudfront.types.vpc_origin_endpoint_config.VpcOriginEndpointConfig"
    )
    """<p>The VPC origin endpoint configuration.</p>"""
    tags: NotRequired["capo_cloudfront.types.tags.Tags"]


# --- restXml ser/de ---
def _serialize_xml(value: CreateVpcOriginRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.vpc_origin_endpoint_config

    capo_cloudfront.types.vpc_origin_endpoint_config._serialize_xml(
        value["vpc_origin_endpoint_config"], el, "VpcOriginEndpointConfig"
    )
    if "tags" in value:
        import capo_cloudfront.types.tags

        capo_cloudfront.types.tags._serialize_xml(value["tags"], el, "Tags")
