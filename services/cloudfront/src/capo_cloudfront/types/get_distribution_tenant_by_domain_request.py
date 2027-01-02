"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetDistributionTenantByDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetDistributionTenantByDomainRequest(TypedDict, closed=True):
    domain: "capo_cloudfront.types.string.string"
    """<p>A domain name associated with the target distribution tenant.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: GetDistributionTenantByDomainRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
