"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListGoalsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.goal_list


class ListGoalsResponse(TypedDict, closed=True):
    goals: "capo_devops_agent.types.goal_list.GoalList"
    """<p>List of goals matching the criteria</p>"""
    next_token: NotRequired["str"]
    """<p>Pagination token for the next set of results</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListGoalsResponse:
    out: ListGoalsResponse = {}  # type: ignore[typeddict-item]
    if data.get("goals") is not None:
        import capo_devops_agent.types.goal_list

        out["goals"] = capo_devops_agent.types.goal_list._deserialize_json(
            data["goals"]
        )
    else:
        out["goals"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
