"""Generated from Smithy shape ``com.amazonaws.cloudfront#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.resource_arn
    import capo_cloudfront.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource: "capo_cloudfront.types.resource_arn.ResourceARN"
    """<p>An ARN of a CloudFront resource.</p>"""
    tag_keys: "capo_cloudfront.types.tag_keys.TagKeys"
    """<p>A complex type that contains zero or more <code>Tag</code> key elements.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: UntagResourceRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.tag_keys

    capo_cloudfront.types.tag_keys._serialize_xml(value["tag_keys"], el, "TagKeys")
