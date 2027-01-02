"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheNodeTypeSpecificValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string


class CacheNodeTypeSpecificValue(TypedDict, closed=True):
    cache_node_type: NotRequired["capo_elasticache.types.string.String"]
    """<p>The cache node type for which this value applies.</p>"""
    value: NotRequired["capo_elasticache.types.string.String"]
    """<p>The value for the cache node type.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheNodeTypeSpecificValue:
    out: CacheNodeTypeSpecificValue = {}  # type: ignore[typeddict-item]
    child_cache_node_type = el.find("CacheNodeType")
    if child_cache_node_type is not None:
        out["cache_node_type"] = str(child_cache_node_type.text or "")
    child_value = el.find("Value")
    if child_value is not None:
        out["value"] = str(child_value.text or "")
    return out
