"""Generated from Smithy shape ``com.amazonaws.elasticache#NodeGroupMemberUpdateStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.node_group_member_update_status

NodeGroupMemberUpdateStatusList: TypeAlias = list[
    "capo_elasticache.types.node_group_member_update_status.NodeGroupMemberUpdateStatus"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> NodeGroupMemberUpdateStatusList:
    import capo_elasticache.types.node_group_member_update_status

    out: NodeGroupMemberUpdateStatusList = []
    for child in el.findall("NodeGroupMemberUpdateStatus"):
        out.append(
            capo_elasticache.types.node_group_member_update_status._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> NodeGroupMemberUpdateStatusList:
    import capo_elasticache.types.node_group_member_update_status

    out: NodeGroupMemberUpdateStatusList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.node_group_member_update_status._deserialize_query(
                child
            )
        )
    return out
