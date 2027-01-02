"""Generated from Smithy shape ``com.amazonaws.cloudfront#DistributionTenantAssociationFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class DistributionTenantAssociationFilter(TypedDict, closed=True):
    distribution_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The distribution ID to filter by. You can find distribution tenants associated with a specific distribution.</p>"""
    connection_group_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The ID of the connection group to filter by. You can find distribution tenants associated with a specific connection group.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DistributionTenantAssociationFilter, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "distribution_id" in value:
        SubElement(el, "DistributionId").text = str(value["distribution_id"])
    if "connection_group_id" in value:
        SubElement(el, "ConnectionGroupId").text = str(value["connection_group_id"])
