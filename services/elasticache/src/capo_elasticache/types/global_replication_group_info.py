"""Generated from Smithy shape ``com.amazonaws.elasticache#GlobalReplicationGroupInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string


class GlobalReplicationGroupInfo(TypedDict, closed=True):
    global_replication_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the Global datastore</p>"""
    global_replication_group_member_role: NotRequired[
        "capo_elasticache.types.string.String"
    ]
    """<p>The role of the replication group in a Global datastore. Can be primary or secondary.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GlobalReplicationGroupInfo:
    out: GlobalReplicationGroupInfo = {}  # type: ignore[typeddict-item]
    child_global_replication_group_id = el.find("GlobalReplicationGroupId")
    if child_global_replication_group_id is not None:
        out["global_replication_group_id"] = str(
            child_global_replication_group_id.text or ""
        )
    child_global_replication_group_member_role = el.find(
        "GlobalReplicationGroupMemberRole"
    )
    if child_global_replication_group_member_role is not None:
        out["global_replication_group_member_role"] = str(
            child_global_replication_group_member_role.text or ""
        )
    return out
