"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateDistributionTenantResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_tenant
    import capo_cloudfront.types.string


class UpdateDistributionTenantResult(TypedDict, closed=True):
    distribution_tenant: NotRequired[
        "capo_cloudfront.types.distribution_tenant.DistributionTenant"
    ]
    """<p>The distribution tenant that you're updating.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the distribution tenant.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> UpdateDistributionTenantResult:
    out: UpdateDistributionTenantResult = {}  # type: ignore[typeddict-item]
    child_distribution_tenant = el.find("DistributionTenant")
    if child_distribution_tenant is not None:
        import capo_cloudfront.types.distribution_tenant

        out["distribution_tenant"] = (
            capo_cloudfront.types.distribution_tenant._deserialize_xml(
                child_distribution_tenant
            )
        )
    return out
