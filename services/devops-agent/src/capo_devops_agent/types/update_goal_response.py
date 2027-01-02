"""Generated from Smithy shape ``com.amazonaws.devopsagent#UpdateGoalResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_devops_agent.types.goal


class UpdateGoalResponse(TypedDict, closed=True):
    goal: "capo_devops_agent.types.goal.Goal"
    """<p>The updated goal object</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateGoalResponse:
    out: UpdateGoalResponse = {}  # type: ignore[typeddict-item]
    if data.get("goal") is not None:
        import capo_devops_agent.types.goal

        out["goal"] = capo_devops_agent.types.goal._deserialize_json(data["goal"])
    else:
        raise DeserializationError("UpdateGoalResponse.goal required")
    return out
