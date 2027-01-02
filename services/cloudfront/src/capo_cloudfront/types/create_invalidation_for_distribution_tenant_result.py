"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateInvalidationForDistributionTenantResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.invalidation
    import capo_cloudfront.types.string


class CreateInvalidationForDistributionTenantResult(TypedDict, closed=True):
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The location for the invalidation.</p>"""
    invalidation: NotRequired["capo_cloudfront.types.invalidation.Invalidation"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateInvalidationForDistributionTenantResult:
    out: CreateInvalidationForDistributionTenantResult = {}  # type: ignore[typeddict-item]
    child_invalidation = el.find("Invalidation")
    if child_invalidation is not None:
        import capo_cloudfront.types.invalidation

        out["invalidation"] = capo_cloudfront.types.invalidation._deserialize_xml(
            child_invalidation
        )
    return out
