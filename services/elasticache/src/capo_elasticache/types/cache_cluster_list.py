"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_cluster

CacheClusterList: TypeAlias = list["capo_elasticache.types.cache_cluster.CacheCluster"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheClusterList:
    import capo_elasticache.types.cache_cluster

    out: CacheClusterList = []
    for child in el.findall("CacheCluster"):
        out.append(capo_elasticache.types.cache_cluster._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> CacheClusterList:
    import capo_elasticache.types.cache_cluster

    out: CacheClusterList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.cache_cluster._deserialize_query(child))
    return out
