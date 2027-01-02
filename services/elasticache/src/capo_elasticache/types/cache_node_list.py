"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheNodeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_node

CacheNodeList: TypeAlias = list["capo_elasticache.types.cache_node.CacheNode"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheNodeList:
    import capo_elasticache.types.cache_node

    out: CacheNodeList = []
    for child in el.findall("CacheNode"):
        out.append(capo_elasticache.types.cache_node._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CacheNodeList:
    import capo_elasticache.types.cache_node

    out: CacheNodeList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.cache_node._deserialize_query(child))
    return out
