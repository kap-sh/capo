"""Generated from Smithy shape ``com.amazonaws.cloudfront#CachePolicySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element
from capo_cloudfront.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudfront.types.cache_policy
    import capo_cloudfront.types.cache_policy_type


class CachePolicySummary(TypedDict, closed=True):
    type: "capo_cloudfront.types.cache_policy_type.CachePolicyType"
    """<p>The type of cache policy, either <code>managed</code> (created by Amazon Web Services) or <code>custom</code> (created in this Amazon Web Services account).</p>"""
    cache_policy: "capo_cloudfront.types.cache_policy.CachePolicy"
    """<p>The cache policy.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CachePolicySummary:
    out: CachePolicySummary = {}  # type: ignore[typeddict-item]
    child_type = el.find("Type")
    if child_type is not None:
        import capo_cloudfront.types.cache_policy_type

        out["type"] = capo_cloudfront.types.cache_policy_type._deserialize_xml(
            child_type
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_cloudfront.types.cache_policy_type.CachePolicyType", ""
        )
    child_cache_policy = el.find("CachePolicy")
    if child_cache_policy is not None:
        import capo_cloudfront.types.cache_policy

        out["cache_policy"] = capo_cloudfront.types.cache_policy._deserialize_xml(
            child_cache_policy
        )
    else:
        raise DeserializationError("CachePolicySummary.cache_policy required")
    return out
