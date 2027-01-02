"""Generated from Smithy shape ``com.amazonaws.elasticache#ModifyCacheClusterResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_cluster


class ModifyCacheClusterResult(TypedDict, closed=True):
    cache_cluster: NotRequired["capo_elasticache.types.cache_cluster.CacheCluster"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyCacheClusterResult:
    out: ModifyCacheClusterResult = {}  # type: ignore[typeddict-item]
    child_cache_cluster = el.find("CacheCluster")
    if child_cache_cluster is not None:
        import capo_elasticache.types.cache_cluster

        out["cache_cluster"] = capo_elasticache.types.cache_cluster._deserialize_query(
            child_cache_cluster
        )
    return out
