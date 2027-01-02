"""Generated from Smithy shape ``com.amazonaws.cloudfront#PutResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class PutResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: "capo_cloudfront.types.string.string"
    """<p>The Amazon Resource Name (ARN) of the CloudFront resource for which the policy is being created.</p>"""
    policy_document: "capo_cloudfront.types.string.string"
    """<p>The JSON-formatted resource policy to create.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: PutResourcePolicyRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "ResourceArn").text = str(value["resource_arn"])
    SubElement(el, "PolicyDocument").text = str(value["policy_document"])
