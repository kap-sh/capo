"""Generated from Smithy shape ``com.amazonaws.elasticache#ModifyReplicationGroupShardConfigurationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.boolean
    import capo_elasticache.types.integer
    import capo_elasticache.types.node_groups_to_remove_list
    import capo_elasticache.types.node_groups_to_retain_list
    import capo_elasticache.types.resharding_configuration_list
    import capo_elasticache.types.string


class ModifyReplicationGroupShardConfigurationMessage(TypedDict, closed=True):
    replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the Valkey or Redis OSS (cluster mode enabled) cluster (replication group) on which the shards are to be configured.</p>"""
    node_group_count: NotRequired["capo_elasticache.types.integer.Integer"]
    """<p>The number of node groups (shards) that results from the modification of the shard configuration.</p>"""
    apply_immediately: NotRequired["capo_elasticache.types.boolean.Boolean"]
    """<p>Indicates that the shard reconfiguration process begins immediately. At present, the only permitted value for this parameter is <code>true</code>.</p> <p>Value: true</p>"""
    resharding_configuration: NotRequired[
        "capo_elasticache.types.resharding_configuration_list.ReshardingConfigurationList"
    ]
    """<p>Specifies the preferred availability zones for each node group in the cluster. If the value of <code>NodeGroupCount</code> is greater than the current number of node groups (shards), you can use this parameter to specify the preferred availability zones of the cluster's shards. If you omit this parameter ElastiCache selects availability zones for you.</p> <p>You can specify this parameter only if the value of <code>NodeGroupCount</code> is greater than the current number of node groups (shards).</p>"""
    node_groups_to_remove: NotRequired[
        "capo_elasticache.types.node_groups_to_remove_list.NodeGroupsToRemoveList"
    ]
    """<p>If the value of <code>NodeGroupCount</code> is less than the current number of node groups (shards), then either <code>NodeGroupsToRemove</code> or <code>NodeGroupsToRetain</code> is required. <code>NodeGroupsToRemove</code> is a list of <code>NodeGroupId</code>s to remove from the cluster.</p> <p>ElastiCache will attempt to remove all node groups listed by <code>NodeGroupsToRemove</code> from the cluster.</p>"""
    node_groups_to_retain: NotRequired[
        "capo_elasticache.types.node_groups_to_retain_list.NodeGroupsToRetainList"
    ]
    """<p>If the value of <code>NodeGroupCount</code> is less than the current number of node groups (shards), then either <code>NodeGroupsToRemove</code> or <code>NodeGroupsToRetain</code> is required. <code>NodeGroupsToRetain</code> is a list of <code>NodeGroupId</code>s to retain in the cluster.</p> <p>ElastiCache will attempt to remove all node groups except those listed by <code>NodeGroupsToRetain</code> from the cluster.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyReplicationGroupShardConfigurationMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "replication_group_id" in value:
        pairs.append(
            (f"{key_prefix}ReplicationGroupId", str(value["replication_group_id"]))
        )
    if "node_group_count" in value:
        pairs.append((f"{key_prefix}NodeGroupCount", str(value["node_group_count"])))
    if "apply_immediately" in value:
        pairs.append(
            (
                f"{key_prefix}ApplyImmediately",
                "true" if value["apply_immediately"] else "false",
            )
        )
    if "resharding_configuration" in value:
        import capo_elasticache.types.resharding_configuration_list

        capo_elasticache.types.resharding_configuration_list._serialize_query(
            value["resharding_configuration"],
            pairs,
            f"{key_prefix}ReshardingConfiguration",
        )
    if "node_groups_to_remove" in value:
        import capo_elasticache.types.node_groups_to_remove_list

        capo_elasticache.types.node_groups_to_remove_list._serialize_query(
            value["node_groups_to_remove"], pairs, f"{key_prefix}NodeGroupsToRemove"
        )
    if "node_groups_to_retain" in value:
        import capo_elasticache.types.node_groups_to_retain_list

        capo_elasticache.types.node_groups_to_retain_list._serialize_query(
            value["node_groups_to_retain"], pairs, f"{key_prefix}NodeGroupsToRetain"
        )
