"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListDistributionTenantsByCustomizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.string


class ListDistributionTenantsByCustomizationRequest(TypedDict, closed=True):
    web_acl_arn: NotRequired["capo_cloudfront.types.string.string"]
    """<p>Filter by the ARN of the associated WAF web ACL.</p>"""
    certificate_arn: NotRequired["capo_cloudfront.types.string.string"]
    """<p>Filter by the ARN of the associated ACM certificate.</p>"""
    marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The marker for the next set of results.</p>"""
    max_items: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>The maximum number of distribution tenants to return by the specified customization.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ListDistributionTenantsByCustomizationRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "web_acl_arn" in value:
        SubElement(el, "WebACLArn").text = str(value["web_acl_arn"])
    if "certificate_arn" in value:
        SubElement(el, "CertificateArn").text = str(value["certificate_arn"])
    if "marker" in value:
        SubElement(el, "Marker").text = str(value["marker"])
    if "max_items" in value:
        SubElement(el, "MaxItems").text = str(value["max_items"])
