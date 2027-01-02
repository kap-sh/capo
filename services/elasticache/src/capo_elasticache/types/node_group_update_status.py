"""Generated from Smithy shape ``com.amazonaws.elasticache#NodeGroupUpdateStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.node_group_member_update_status_list
    import capo_elasticache.types.string


class NodeGroupUpdateStatus(TypedDict, closed=True):
    node_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The ID of the node group</p>"""
    node_group_member_update_status: NotRequired[
        "capo_elasticache.types.node_group_member_update_status_list.NodeGroupMemberUpdateStatusList"
    ]
    """<p>The status of the service update on the node group member</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> NodeGroupUpdateStatus:
    out: NodeGroupUpdateStatus = {}  # type: ignore[typeddict-item]
    child_node_group_id = el.find("NodeGroupId")
    if child_node_group_id is not None:
        out["node_group_id"] = str(child_node_group_id.text or "")
    child_node_group_member_update_status = el.find("NodeGroupMemberUpdateStatus")
    if child_node_group_member_update_status is not None:
        import capo_elasticache.types.node_group_member_update_status_list

        out["node_group_member_update_status"] = (
            capo_elasticache.types.node_group_member_update_status_list._deserialize_query(
                child_node_group_member_update_status
            )
        )
    return out
