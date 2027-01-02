"""Generated from Smithy shape ``com.amazonaws.elasticache#DisassociateGlobalReplicationGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.string


class DisassociateGlobalReplicationGroupMessage(TypedDict, closed=True):
    global_replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the Global datastore</p>"""
    replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the secondary cluster you wish to remove from the Global datastore</p>"""
    replication_group_region: NotRequired["capo_elasticache.types.string.String"]
    """<p>The Amazon region of secondary cluster you wish to remove from the Global datastore</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DisassociateGlobalReplicationGroupMessage,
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
    if "replication_group_id" in value:
        pairs.append(
            (f"{key_prefix}ReplicationGroupId", str(value["replication_group_id"]))
        )
    if "replication_group_region" in value:
        pairs.append(
            (
                f"{key_prefix}ReplicationGroupRegion",
                str(value["replication_group_region"]),
            )
        )
