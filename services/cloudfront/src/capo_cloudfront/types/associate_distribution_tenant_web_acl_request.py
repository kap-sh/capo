"""Generated from Smithy shape ``com.amazonaws.cloudfront#AssociateDistributionTenantWebACLRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class AssociateDistributionTenantWebACLRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The ID of the distribution tenant.</p>"""
    web_acl_arn: "capo_cloudfront.types.string.string"
    """<p>The Amazon Resource Name (ARN) of the WAF web ACL to associate.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current <code>ETag</code> of the distribution tenant. This value is returned in the response of the <code>GetDistributionTenant</code> API operation.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: AssociateDistributionTenantWebACLRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "WebACLArn").text = str(value["web_acl_arn"])
