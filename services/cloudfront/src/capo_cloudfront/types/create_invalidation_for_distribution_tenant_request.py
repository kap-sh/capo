"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateInvalidationForDistributionTenantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.invalidation_batch
    import capo_cloudfront.types.string


class CreateInvalidationForDistributionTenantRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>The ID of the distribution tenant.</p>"""
    invalidation_batch: "capo_cloudfront.types.invalidation_batch.InvalidationBatch"


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateInvalidationForDistributionTenantRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.invalidation_batch

    capo_cloudfront.types.invalidation_batch._serialize_xml(
        value["invalidation_batch"], el, "InvalidationBatch"
    )
