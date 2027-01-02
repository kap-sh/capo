"""Generated from Smithy shape ``com.amazonaws.elasticache#DescribeUpdateActionsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.boolean_optional
    import capo_elasticache.types.cache_cluster_id_list
    import capo_elasticache.types.integer_optional
    import capo_elasticache.types.replication_group_id_list
    import capo_elasticache.types.service_update_status_list
    import capo_elasticache.types.string
    import capo_elasticache.types.time_range_filter
    import capo_elasticache.types.update_action_status_list


class DescribeUpdateActionsMessage(TypedDict, closed=True):
    service_update_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>The unique ID of the service update</p>"""
    replication_group_ids: NotRequired[
        "capo_elasticache.types.replication_group_id_list.ReplicationGroupIdList"
    ]
    """<p>The replication group IDs</p>"""
    cache_cluster_ids: NotRequired[
        "capo_elasticache.types.cache_cluster_id_list.CacheClusterIdList"
    ]
    """<p>The cache cluster IDs</p>"""
    engine: NotRequired["capo_elasticache.types.string.String"]
    """<p>The Elasticache engine to which the update applies. Either Valkey, Redis OSS or Memcached.</p>"""
    service_update_status: NotRequired[
        "capo_elasticache.types.service_update_status_list.ServiceUpdateStatusList"
    ]
    """<p>The status of the service update</p>"""
    service_update_time_range: NotRequired[
        "capo_elasticache.types.time_range_filter.TimeRangeFilter"
    ]
    """<p>The range of time specified to search for service updates that are in available status</p>"""
    update_action_status: NotRequired[
        "capo_elasticache.types.update_action_status_list.UpdateActionStatusList"
    ]
    """<p>The status of the update action.</p>"""
    show_node_level_update_status: NotRequired[
        "capo_elasticache.types.boolean_optional.BooleanOptional"
    ]
    """<p>Dictates whether to include node level update status in the response </p>"""
    max_records: NotRequired["capo_elasticache.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of records to include in the response</p>"""
    marker: NotRequired["capo_elasticache.types.string.String"]
    """<p>An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeUpdateActionsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "service_update_name" in value:
        pairs.append(
            (f"{key_prefix}ServiceUpdateName", str(value["service_update_name"]))
        )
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
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "service_update_status" in value:
        import capo_elasticache.types.service_update_status_list

        capo_elasticache.types.service_update_status_list._serialize_query(
            value["service_update_status"], pairs, f"{key_prefix}ServiceUpdateStatus"
        )
    if "service_update_time_range" in value:
        import capo_elasticache.types.time_range_filter

        capo_elasticache.types.time_range_filter._serialize_query(
            value["service_update_time_range"],
            pairs,
            f"{key_prefix}ServiceUpdateTimeRange",
        )
    if "update_action_status" in value:
        import capo_elasticache.types.update_action_status_list

        capo_elasticache.types.update_action_status_list._serialize_query(
            value["update_action_status"], pairs, f"{key_prefix}UpdateActionStatus"
        )
    if "show_node_level_update_status" in value:
        pairs.append(
            (
                f"{key_prefix}ShowNodeLevelUpdateStatus",
                "true" if value["show_node_level_update_status"] else "false",
            )
        )
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
