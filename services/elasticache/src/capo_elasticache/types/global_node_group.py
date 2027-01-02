"""Generated from Smithy shape ``com.amazonaws.elasticache#GlobalNodeGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string


class GlobalNodeGroup(TypedDict, closed=True):
    global_node_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the global node group</p>"""
    slots: NotRequired["capo_elasticache.types.string.String"]
    """<p>The keyspace for this node group</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GlobalNodeGroup:
    out: GlobalNodeGroup = {}  # type: ignore[typeddict-item]
    child_global_node_group_id = el.find("GlobalNodeGroupId")
    if child_global_node_group_id is not None:
        out["global_node_group_id"] = str(child_global_node_group_id.text or "")
    child_slots = el.find("Slots")
    if child_slots is not None:
        out["slots"] = str(child_slots.text or "")
    return out
