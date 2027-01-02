"""Generated from Smithy shape ``com.amazonaws.cloudfront#DistributionTenantList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_tenant_summary

DistributionTenantList: TypeAlias = list[
    "capo_cloudfront.types.distribution_tenant_summary.DistributionTenantSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DistributionTenantList:
    import capo_cloudfront.types.distribution_tenant_summary

    out: DistributionTenantList = []
    for child in el.findall("DistributionTenantSummary"):
        out.append(
            capo_cloudfront.types.distribution_tenant_summary._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> DistributionTenantList:
    import capo_cloudfront.types.distribution_tenant_summary

    out: DistributionTenantList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.distribution_tenant_summary._deserialize_xml(child)
        )
    return out
