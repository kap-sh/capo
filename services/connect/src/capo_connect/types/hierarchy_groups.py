"""Generated from Smithy shape ``com.amazonaws.connect#HierarchyGroups``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_hierarchy_group


class HierarchyGroups(TypedDict, closed=True):
    level1: NotRequired["capo_connect.types.agent_hierarchy_group.AgentHierarchyGroup"]
    """<p>The group at level one of the agent hierarchy.</p>"""
    level2: NotRequired["capo_connect.types.agent_hierarchy_group.AgentHierarchyGroup"]
    """<p>The group at level two of the agent hierarchy.</p>"""
    level3: NotRequired["capo_connect.types.agent_hierarchy_group.AgentHierarchyGroup"]
    """<p>The group at level three of the agent hierarchy.</p>"""
    level4: NotRequired["capo_connect.types.agent_hierarchy_group.AgentHierarchyGroup"]
    """<p>The group at level four of the agent hierarchy.</p>"""
    level5: NotRequired["capo_connect.types.agent_hierarchy_group.AgentHierarchyGroup"]
    """<p>The group at level five of the agent hierarchy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HierarchyGroups:
    out: HierarchyGroups = {}  # type: ignore[typeddict-item]
    if data.get("Level1") is not None:
        import capo_connect.types.agent_hierarchy_group

        out["level1"] = capo_connect.types.agent_hierarchy_group._deserialize_json(
            data["Level1"]
        )
    if data.get("Level2") is not None:
        import capo_connect.types.agent_hierarchy_group

        out["level2"] = capo_connect.types.agent_hierarchy_group._deserialize_json(
            data["Level2"]
        )
    if data.get("Level3") is not None:
        import capo_connect.types.agent_hierarchy_group

        out["level3"] = capo_connect.types.agent_hierarchy_group._deserialize_json(
            data["Level3"]
        )
    if data.get("Level4") is not None:
        import capo_connect.types.agent_hierarchy_group

        out["level4"] = capo_connect.types.agent_hierarchy_group._deserialize_json(
            data["Level4"]
        )
    if data.get("Level5") is not None:
        import capo_connect.types.agent_hierarchy_group

        out["level5"] = capo_connect.types.agent_hierarchy_group._deserialize_json(
            data["Level5"]
        )
    return out
