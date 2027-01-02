"""Generated from Smithy shape ``com.amazonaws.elasticache#NodeGroupsToRemoveList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.allowed_node_group_id

NodeGroupsToRemoveList: TypeAlias = list[
    "capo_elasticache.types.allowed_node_group_id.AllowedNodeGroupId"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: NodeGroupsToRemoveList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.NodeGroupToRemove.{n}", str(item)))


def _serialize_query_flat(
    value: NodeGroupsToRemoveList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
