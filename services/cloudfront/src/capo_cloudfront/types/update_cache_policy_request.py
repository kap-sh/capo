"""Generated from Smithy shape ``com.amazonaws.cloudfront#UpdateCachePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.cache_policy_config
    import capo_cloudfront.types.string


class UpdateCachePolicyRequest(TypedDict, closed=True):
    cache_policy_config: "capo_cloudfront.types.cache_policy_config.CachePolicyConfig"
    """<p>A cache policy configuration.</p>"""
    id: "capo_cloudfront.types.string.string"
    """<p>The unique identifier for the cache policy that you are updating. The identifier is returned in a cache behavior's <code>CachePolicyId</code> field in the response to <code>GetDistributionConfig</code>.</p>"""
    if_match: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The version of the cache policy that you are updating. The version is returned in the cache policy's <code>ETag</code> field in the response to <code>GetCachePolicyConfig</code>.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: UpdateCachePolicyRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.cache_policy_config

    capo_cloudfront.types.cache_policy_config._serialize_xml(
        value["cache_policy_config"], el, "CachePolicyConfig"
    )
