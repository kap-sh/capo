"""Generated from Smithy shape ``com.amazonaws.cloudfront#AssociateDistributionTenantWebACLResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class AssociateDistributionTenantWebACLResult(TypedDict, closed=True):
    id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The ID of the distribution tenant.</p>"""
    web_acl_arn: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The ARN of the WAF web ACL that you associated with the distribution tenant.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the distribution tenant.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AssociateDistributionTenantWebACLResult:
    out: AssociateDistributionTenantWebACLResult = {}  # type: ignore[typeddict-item]
    child_id = el.find("Id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    child_web_acl_arn = el.find("WebACLArn")
    if child_web_acl_arn is not None:
        out["web_acl_arn"] = str(child_web_acl_arn.text or "")
    return out
