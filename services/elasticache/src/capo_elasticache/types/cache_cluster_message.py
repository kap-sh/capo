"""Generated from Smithy shape ``com.amazonaws.elasticache#CacheClusterMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.cache_cluster_list
    import capo_elasticache.types.string


class CacheClusterMessage(TypedDict, closed=True):
    marker: NotRequired["capo_elasticache.types.string.String"]
    """<p>Provides an identifier to allow retrieval of paginated results.</p>"""
    cache_clusters: NotRequired[
        "capo_elasticache.types.cache_cluster_list.CacheClusterList"
    ]
    """<p>A list of clusters. Each item in the list contains detailed information about one cluster.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CacheClusterMessage:
    out: CacheClusterMessage = {}  # type: ignore[typeddict-item]
    child_marker = el.find("Marker")
    if child_marker is not None:
        out["marker"] = str(child_marker.text or "")
    child_cache_clusters = el.find("CacheClusters")
    if child_cache_clusters is not None:
        import capo_elasticache.types.cache_cluster_list

        out["cache_clusters"] = (
            capo_elasticache.types.cache_cluster_list._deserialize_query(
                child_cache_clusters
            )
        )
    return out
