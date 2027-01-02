"""Generated from Smithy shape ``com.amazonaws.connect#HierarchyPath``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.hierarchy_group_summary


class HierarchyPath(TypedDict, closed=True):
    level_one: NotRequired[
        "capo_connect.types.hierarchy_group_summary.HierarchyGroupSummary"
    ]
    """<p>Information about level one.</p>"""
    level_two: NotRequired[
        "capo_connect.types.hierarchy_group_summary.HierarchyGroupSummary"
    ]
    """<p>Information about level two.</p>"""
    level_three: NotRequired[
        "capo_connect.types.hierarchy_group_summary.HierarchyGroupSummary"
    ]
    """<p>Information about level three.</p>"""
    level_four: NotRequired[
        "capo_connect.types.hierarchy_group_summary.HierarchyGroupSummary"
    ]
    """<p>Information about level four.</p>"""
    level_five: NotRequired[
        "capo_connect.types.hierarchy_group_summary.HierarchyGroupSummary"
    ]
    """<p>Information about level five.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> HierarchyPath:
    out: HierarchyPath = {}  # type: ignore[typeddict-item]
    if data.get("LevelOne") is not None:
        import capo_connect.types.hierarchy_group_summary

        out["level_one"] = capo_connect.types.hierarchy_group_summary._deserialize_json(
            data["LevelOne"]
        )
    if data.get("LevelTwo") is not None:
        import capo_connect.types.hierarchy_group_summary

        out["level_two"] = capo_connect.types.hierarchy_group_summary._deserialize_json(
            data["LevelTwo"]
        )
    if data.get("LevelThree") is not None:
        import capo_connect.types.hierarchy_group_summary

        out["level_three"] = (
            capo_connect.types.hierarchy_group_summary._deserialize_json(
                data["LevelThree"]
            )
        )
    if data.get("LevelFour") is not None:
        import capo_connect.types.hierarchy_group_summary

        out["level_four"] = (
            capo_connect.types.hierarchy_group_summary._deserialize_json(
                data["LevelFour"]
            )
        )
    if data.get("LevelFive") is not None:
        import capo_connect.types.hierarchy_group_summary

        out["level_five"] = (
            capo_connect.types.hierarchy_group_summary._deserialize_json(
                data["LevelFive"]
            )
        )
    return out
