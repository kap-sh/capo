"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateCachePolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.cache_policy
    import capo_cloudfront.types.string


class CreateCachePolicyResult(TypedDict, closed=True):
    cache_policy: NotRequired["capo_cloudfront.types.cache_policy.CachePolicy"]
    """<p>A cache policy.</p>"""
    location: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The fully qualified URI of the cache policy just created.</p>"""
    e_tag: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The current version of the cache policy.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateCachePolicyResult:
    out: CreateCachePolicyResult = {}  # type: ignore[typeddict-item]
    child_cache_policy = el.find("CachePolicy")
    if child_cache_policy is not None:
        import capo_cloudfront.types.cache_policy

        out["cache_policy"] = capo_cloudfront.types.cache_policy._deserialize_xml(
            child_cache_policy
        )
    return out
