"""Generated from Smithy shape ``com.amazonaws.elasticache#DeleteGlobalReplicationGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.boolean
    import capo_elasticache.types.string


class DeleteGlobalReplicationGroupMessage(TypedDict, closed=True):
    global_replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the Global datastore</p>"""
    retain_primary_replication_group: NotRequired[
        "capo_elasticache.types.boolean.Boolean"
    ]
    """<p>The primary replication group is retained as a standalone replication group. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteGlobalReplicationGroupMessage,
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
    if "retain_primary_replication_group" in value:
        pairs.append(
            (
                f"{key_prefix}RetainPrimaryReplicationGroup",
                "true" if value["retain_primary_replication_group"] else "false",
            )
        )
