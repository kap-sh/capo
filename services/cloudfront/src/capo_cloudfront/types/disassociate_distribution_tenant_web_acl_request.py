"""Generated from Smithy shape ``com.amazonaws.cloudfront#DisassociateDistributionTenantWebACLRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class DisassociateDistributionTenantWebACLRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The ID of the distribution tenant.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the distribution tenant that you're disassociating from the WAF web ACL. This is the <code>ETag</code> value returned in the response to the <code>GetDistributionTenant</code> API operation.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DisassociateDistributionTenantWebACLRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
