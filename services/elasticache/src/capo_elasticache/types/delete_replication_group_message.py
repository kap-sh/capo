"""Generated from Smithy shape ``com.amazonaws.elasticache#DeleteReplicationGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.boolean_optional
    import capo_elasticache.types.string


class DeleteReplicationGroupMessage(TypedDict, closed=True):
    replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The identifier for the cluster to be deleted. This parameter is not case sensitive.</p>"""
    retain_primary_cluster: NotRequired[
        "capo_elasticache.types.boolean_optional.BooleanOptional"
    ]
    """<p>If set to <code>true</code>, all of the read replicas are deleted, but the primary node is retained.</p>"""
    final_snapshot_identifier: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of a final node group (shard) snapshot. ElastiCache creates the snapshot from the primary node in the cluster, rather than one of the replicas; this is to ensure that it captures the freshest data. After the final snapshot is taken, the replication group is immediately deleted.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteReplicationGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "replication_group_id" in value:
        pairs.append(
            (f"{key_prefix}ReplicationGroupId", str(value["replication_group_id"]))
        )
    if "retain_primary_cluster" in value:
        pairs.append(
            (
                f"{key_prefix}RetainPrimaryCluster",
                "true" if value["retain_primary_cluster"] else "false",
            )
        )
    if "final_snapshot_identifier" in value:
        pairs.append(
            (
                f"{key_prefix}FinalSnapshotIdentifier",
                str(value["final_snapshot_identifier"]),
            )
        )
