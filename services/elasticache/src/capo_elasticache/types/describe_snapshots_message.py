"""Generated from Smithy shape ``com.amazonaws.elasticache#DescribeSnapshotsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.boolean_optional
    import capo_elasticache.types.integer_optional
    import capo_elasticache.types.string


class DescribeSnapshotsMessage(TypedDict, closed=True):
    replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>A user-supplied replication group identifier. If this parameter is specified, only snapshots associated with that specific replication group are described.</p>"""
    cache_cluster_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>A user-supplied cluster identifier. If this parameter is specified, only snapshots associated with that specific cluster are described.</p>"""
    snapshot_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>A user-supplied name of the snapshot. If this parameter is specified, only this snapshot are described.</p>"""
    snapshot_source: NotRequired["capo_elasticache.types.string.String"]
    """<p>If set to <code>system</code>, the output shows snapshots that were automatically created by ElastiCache. If set to <code>user</code> the output shows snapshots that were manually created. If omitted, the output shows both automatically and manually created snapshots.</p>"""
    marker: NotRequired["capo_elasticache.types.string.String"]
    """<p>An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by <code>MaxRecords</code>.</p>"""
    max_records: NotRequired["capo_elasticache.types.integer_optional.IntegerOptional"]
    """<p>The maximum number of records to include in the response. If more records exist than the specified <code>MaxRecords</code> value, a marker is included in the response so that the remaining results can be retrieved.</p> <p>Default: 50</p> <p>Constraints: minimum 20; maximum 50.</p>"""
    show_node_group_config: NotRequired[
        "capo_elasticache.types.boolean_optional.BooleanOptional"
    ]
    """<p>A Boolean value which if true, the node group (shard) configuration is included in the snapshot description.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeSnapshotsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "replication_group_id" in value:
        pairs.append(
            (f"{key_prefix}ReplicationGroupId", str(value["replication_group_id"]))
        )
    if "cache_cluster_id" in value:
        pairs.append((f"{key_prefix}CacheClusterId", str(value["cache_cluster_id"])))
    if "snapshot_name" in value:
        pairs.append((f"{key_prefix}SnapshotName", str(value["snapshot_name"])))
    if "snapshot_source" in value:
        pairs.append((f"{key_prefix}SnapshotSource", str(value["snapshot_source"])))
    if "marker" in value:
        pairs.append((f"{key_prefix}Marker", str(value["marker"])))
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
    if "show_node_group_config" in value:
        pairs.append(
            (
                f"{key_prefix}ShowNodeGroupConfig",
                "true" if value["show_node_group_config"] else "false",
            )
        )
