"""Generated from Smithy shape ``com.amazonaws.wellarchitected#Scope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.goal_id_list
    import capo_wellarchitected.types.pillar_items
    import capo_wellarchitected.types.pillars


class Scope(TypedDict, closed=True):
    pillars: "capo_wellarchitected.types.pillars.Pillars"
    """<p>The Amazon Web Services Well-Architected Framework pillars to include in the generation scope.</p>"""
    goal_ids: NotRequired["capo_wellarchitected.types.goal_id_list.GoalIdList"]
    """<p>Specific goal IDs to focus on during recommendation generation. Use <code>ListAgentGoals</code> to retrieve goal IDs.</p>"""
    items: NotRequired["capo_wellarchitected.types.pillar_items.PillarItems"]
    """<p>An optional per-pillar filter. When you specify items, only the listed items are processed for each pillar. When you omit items, all items are processed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Scope) -> dict:
    out: dict = {}
    import capo_wellarchitected.types.pillars

    out["pillars"] = capo_wellarchitected.types.pillars._serialize_json(
        value["pillars"]
    )
    if "goal_ids" in value:
        import capo_wellarchitected.types.goal_id_list

        out["goalIds"] = capo_wellarchitected.types.goal_id_list._serialize_json(
            value["goal_ids"]
        )
    if "items" in value:
        import capo_wellarchitected.types.pillar_items

        out["items"] = capo_wellarchitected.types.pillar_items._serialize_json(
            value["items"]
        )
    return out


def _deserialize_json(data: dict) -> Scope:
    out: Scope = {}  # type: ignore[typeddict-item]
    if data.get("pillars") is not None:
        import capo_wellarchitected.types.pillars

        out["pillars"] = capo_wellarchitected.types.pillars._deserialize_json(
            data["pillars"]
        )
    else:
        out["pillars"] = []
    if data.get("goalIds") is not None:
        import capo_wellarchitected.types.goal_id_list

        out["goal_ids"] = capo_wellarchitected.types.goal_id_list._deserialize_json(
            data["goalIds"]
        )
    if data.get("items") is not None:
        import capo_wellarchitected.types.pillar_items

        out["items"] = capo_wellarchitected.types.pillar_items._deserialize_json(
            data["items"]
        )
    return out
