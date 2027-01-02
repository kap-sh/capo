"""Generated from Smithy shape ``com.amazonaws.elasticache#ModifyReplicationGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.replication_group


class ModifyReplicationGroupResult(TypedDict, closed=True):
    replication_group: NotRequired[
        "capo_elasticache.types.replication_group.ReplicationGroup"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyReplicationGroupResult:
    out: ModifyReplicationGroupResult = {}  # type: ignore[typeddict-item]
    child_replication_group = el.find("ReplicationGroup")
    if child_replication_group is not None:
        import capo_elasticache.types.replication_group

        out["replication_group"] = (
            capo_elasticache.types.replication_group._deserialize_query(
                child_replication_group
            )
        )
    return out
