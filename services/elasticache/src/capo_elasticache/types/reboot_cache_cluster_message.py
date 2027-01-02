"""Generated from Smithy shape ``com.amazonaws.elasticache#RebootCacheClusterMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.cache_node_ids_list
    import capo_elasticache.types.string


class RebootCacheClusterMessage(TypedDict, closed=True):
    cache_cluster_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The cluster identifier. This parameter is stored as a lowercase string.</p>"""
    cache_node_ids_to_reboot: NotRequired[
        "capo_elasticache.types.cache_node_ids_list.CacheNodeIdsList"
    ]
    """<p>A list of cache node IDs to reboot. A node ID is a numeric identifier (0001, 0002, etc.). To reboot an entire cluster, specify all of the cache node IDs.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RebootCacheClusterMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cache_cluster_id" in value:
        pairs.append((f"{key_prefix}CacheClusterId", str(value["cache_cluster_id"])))
    if "cache_node_ids_to_reboot" in value:
        import capo_elasticache.types.cache_node_ids_list

        capo_elasticache.types.cache_node_ids_list._serialize_query(
            value["cache_node_ids_to_reboot"],
            pairs,
            f"{key_prefix}CacheNodeIdsToReboot",
        )
