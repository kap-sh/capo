"""Generated from Smithy shape ``com.amazonaws.elasticache#DecreaseNodeGroupsInGlobalReplicationGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.global_replication_group


class DecreaseNodeGroupsInGlobalReplicationGroupResult(TypedDict, closed=True):
    global_replication_group: NotRequired[
        "capo_elasticache.types.global_replication_group.GlobalReplicationGroup"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DecreaseNodeGroupsInGlobalReplicationGroupResult:
    out: DecreaseNodeGroupsInGlobalReplicationGroupResult = {}  # type: ignore[typeddict-item]
    child_global_replication_group = el.find("GlobalReplicationGroup")
    if child_global_replication_group is not None:
        import capo_elasticache.types.global_replication_group

        out["global_replication_group"] = (
            capo_elasticache.types.global_replication_group._deserialize_query(
                child_global_replication_group
            )
        )
    return out
