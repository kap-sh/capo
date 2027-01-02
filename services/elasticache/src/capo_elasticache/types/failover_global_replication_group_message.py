"""Generated from Smithy shape ``com.amazonaws.elasticache#FailoverGlobalReplicationGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.string


class FailoverGlobalReplicationGroupMessage(TypedDict, closed=True):
    global_replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the Global datastore</p>"""
    primary_region: NotRequired["capo_elasticache.types.string.String"]
    """<p>The Amazon region of the primary cluster of the Global datastore</p>"""
    primary_replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the primary replication group</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: FailoverGlobalReplicationGroupMessage,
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
    if "primary_region" in value:
        pairs.append((f"{key_prefix}PrimaryRegion", str(value["primary_region"])))
    if "primary_replication_group_id" in value:
        pairs.append(
            (
                f"{key_prefix}PrimaryReplicationGroupId",
                str(value["primary_replication_group_id"]),
            )
        )
