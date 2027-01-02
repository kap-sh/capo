"""Generated from Smithy shape ``com.amazonaws.elasticache#NodeGroupMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.node_group_member

NodeGroupMemberList: TypeAlias = list[
    "capo_elasticache.types.node_group_member.NodeGroupMember"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> NodeGroupMemberList:
    import capo_elasticache.types.node_group_member

    out: NodeGroupMemberList = []
    for child in el.findall("NodeGroupMember"):
        out.append(capo_elasticache.types.node_group_member._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> NodeGroupMemberList:
    import capo_elasticache.types.node_group_member

    out: NodeGroupMemberList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.node_group_member._deserialize_query(child))
    return out
