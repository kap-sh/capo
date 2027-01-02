"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListDistributionTenantsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_tenant_association_filter
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.string


class ListDistributionTenantsRequest(TypedDict, closed=True):
    association_filter: NotRequired[
        "capo_cloudfront.types.distribution_tenant_association_filter.DistributionTenantAssociationFilter"
    ]
    marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The marker for the next set of results.</p>"""
    max_items: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>The maximum number of distribution tenants to return.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ListDistributionTenantsRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "association_filter" in value:
        import capo_cloudfront.types.distribution_tenant_association_filter

        capo_cloudfront.types.distribution_tenant_association_filter._serialize_xml(
            value["association_filter"], el, "AssociationFilter"
        )
    if "marker" in value:
        SubElement(el, "Marker").text = str(value["marker"])
    if "max_items" in value:
        SubElement(el, "MaxItems").text = str(value["max_items"])
