"""Generated from Smithy shape ``com.amazonaws.elasticache#IncreaseNodeGroupsInGlobalReplicationGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.boolean
    import capo_elasticache.types.integer
    import capo_elasticache.types.regional_configuration_list
    import capo_elasticache.types.string


class IncreaseNodeGroupsInGlobalReplicationGroupMessage(TypedDict, closed=True):
    global_replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the Global datastore</p>"""
    node_group_count: NotRequired["capo_elasticache.types.integer.Integer"]
    """<p>Total number of node groups you want</p>"""
    regional_configurations: NotRequired[
        "capo_elasticache.types.regional_configuration_list.RegionalConfigurationList"
    ]
    """<p>Describes the replication group IDs, the Amazon regions where they are stored and the shard configuration for each that comprise the Global datastore</p>"""
    apply_immediately: NotRequired["capo_elasticache.types.boolean.Boolean"]
    """<p>Indicates that the process begins immediately. At present, the only permitted value for this parameter is true.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: IncreaseNodeGroupsInGlobalReplicationGroupMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "global_replication_group_id" in value:
        pairs.append(
            (
                f"{key_prefix}GlobalReplicationGroupId",
                str(value["global_replication_group_id"]),
            )
        )
    if "node_group_count" in value:
        pairs.append((f"{key_prefix}NodeGroupCount", str(value["node_group_count"])))
    if "regional_configurations" in value:
        import capo_elasticache.types.regional_configuration_list

        capo_elasticache.types.regional_configuration_list._serialize_query(
            value["regional_configurations"],
            pairs,
            f"{key_prefix}RegionalConfigurations",
        )
    if "apply_immediately" in value:
        pairs.append(
            (
                f"{key_prefix}ApplyImmediately",
                "true" if value["apply_immediately"] else "false",
            )
        )
