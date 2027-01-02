"""Generated from Smithy shape ``com.amazonaws.cloudfront#DeleteResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class DeleteResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "capo_cloudfront.types.string.string"
    """<p>The Amazon Resource Name (ARN) of the CloudFront resource for which the resource policy should be deleted.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DeleteResourcePolicyRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "ResourceArn").text = str(value["resource_arn"])
