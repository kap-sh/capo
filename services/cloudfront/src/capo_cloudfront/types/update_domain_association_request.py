"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateDomainAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_resource_id
    import capo_cloudfront.types.string


class UpdateDomainAssociationRequest(TypedDict, closed=True):
    domain: "capo_cloudfront.types.string.string"
    """<p>The domain to update.</p>"""
    target_resource: (
        "capo_cloudfront.types.distribution_resource_id.DistributionResourceId"
    )
    """<p>The target standard distribution or distribution tenant resource for the domain. You can specify either <code>DistributionId</code> or <code>DistributionTenantId</code>, but not both.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The value of the <code>ETag</code> identifier for the standard distribution or distribution tenant that will be associated with the domain.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: UpdateDomainAssociationRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "Domain").text = str(value["domain"])
    import capo_cloudfront.types.distribution_resource_id

    capo_cloudfront.types.distribution_resource_id._serialize_xml(
        value["target_resource"], el, "TargetResource"
    )
