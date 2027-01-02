"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateCachePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.cache_policy_config


class CreateCachePolicyRequest(TypedDict, closed=True):
    cache_policy_config: "capo_cloudfront.types.cache_policy_config.CachePolicyConfig"
    """<p>A cache policy configuration.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: CreateCachePolicyRequest, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.cache_policy_config

    capo_cloudfront.types.cache_policy_config._serialize_xml(
        value["cache_policy_config"], el, "CachePolicyConfig"
    )
