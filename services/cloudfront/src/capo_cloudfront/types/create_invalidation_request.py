"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateInvalidationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.invalidation_batch
    import capo_cloudfront.types.string


class CreateInvalidationRequest(TypedDict, closed=True):
    distribution_id: "capo_cloudfront.types.string.string"
    """<p>The distribution's id.</p>"""
    invalidation_batch: "capo_cloudfront.types.invalidation_batch.InvalidationBatch"
    """<p>The batch information for the invalidation.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: CreateInvalidationRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.invalidation_batch

    capo_cloudfront.types.invalidation_batch._serialize_xml(
        value["invalidation_batch"], el, "InvalidationBatch"
    )
