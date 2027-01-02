"""Generated from Smithy shape ``com.amazonaws.rds#DBShardGroupsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_shard_group

DBShardGroupsList: TypeAlias = list["capo_rds.types.db_shard_group.DBShardGroup"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBShardGroupsList:
    import capo_rds.types.db_shard_group

    out: DBShardGroupsList = []
    for child in el.findall("DBShardGroup"):
        out.append(capo_rds.types.db_shard_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBShardGroupsList:
    import capo_rds.types.db_shard_group

    out: DBShardGroupsList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_shard_group._deserialize_query(child))
    return out
