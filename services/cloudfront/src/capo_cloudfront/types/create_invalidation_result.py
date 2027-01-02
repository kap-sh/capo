"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateInvalidationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.invalidation
    import capo_cloudfront.types.string


class CreateInvalidationResult(TypedDict, closed=True):
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The fully qualified URI of the distribution and invalidation batch request, including the <code>Invalidation ID</code>.</p>"""
    invalidation: NotRequired["capo_cloudfront.types.invalidation.Invalidation"]
    """<p>The invalidation's information.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateInvalidationResult:
    out: CreateInvalidationResult = {}  # type: ignore[typeddict-item]
    child_invalidation = el.find("Invalidation")
    if child_invalidation is not None:
        import capo_cloudfront.types.invalidation

        out["invalidation"] = capo_cloudfront.types.invalidation._deserialize_xml(
            child_invalidation
        )
    return out
