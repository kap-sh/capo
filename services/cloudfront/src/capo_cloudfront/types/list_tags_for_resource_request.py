"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.resource_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource: "capo_cloudfront.types.resource_arn.ResourceARN"
    """<p>An ARN of a CloudFront resource.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ListTagsForResourceRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
