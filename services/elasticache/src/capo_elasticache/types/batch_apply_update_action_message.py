"""Generated from Smithy shape ``com.amazonaws.elasticache#BatchApplyUpdateActionMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.cache_cluster_id_list
    import capo_elasticache.types.replication_group_id_list
    import capo_elasticache.types.string


class BatchApplyUpdateActionMessage(TypedDict, closed=True):
    replication_group_ids: NotRequired[
        "capo_elasticache.types.replication_group_id_list.ReplicationGroupIdList"
    ]
    """<p>The replication group IDs</p>"""
    cache_cluster_ids: NotRequired[
        "capo_elasticache.types.cache_cluster_id_list.CacheClusterIdList"
    ]
    """<p>The cache cluster IDs</p>"""
    service_update_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The unique ID of the service update</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: BatchApplyUpdateActionMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "replication_group_ids" in value:
        import capo_elasticache.types.replication_group_id_list

        capo_elasticache.types.replication_group_id_list._serialize_query(
            value["replication_group_ids"], pairs, f"{key_prefix}ReplicationGroupIds"
        )
    if "cache_cluster_ids" in value:
        import capo_elasticache.types.cache_cluster_id_list

        capo_elasticache.types.cache_cluster_id_list._serialize_query(
            value["cache_cluster_ids"], pairs, f"{key_prefix}CacheClusterIds"
        )
    if "service_update_name" in value:
        pairs.append(
            (f"{key_prefix}ServiceUpdateName", str(value["service_update_name"]))
        )
