"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetInvalidationForDistributionTenantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetInvalidationForDistributionTenantRequest(TypedDict, closed=True):
    distribution_tenant_id: "capo_cloudfront.types.string.string"
    """<p>The ID of the distribution tenant.</p>"""
    id: "capo_cloudfront.types.string.string"
    """<p>The ID of the invalidation to retrieve.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: GetInvalidationForDistributionTenantRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
