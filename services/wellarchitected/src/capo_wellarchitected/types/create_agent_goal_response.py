"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateAgentGoalResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_wellarchitected.errors import DeserializationError

if TYPE_CHECKING:
    import capo_wellarchitected.types.goal_summary


class CreateAgentGoalResponse(TypedDict, closed=True):
    goal: "capo_wellarchitected.types.goal_summary.GoalSummary"
    """<p>The created goal summary.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAgentGoalResponse:
    out: CreateAgentGoalResponse = {}  # type: ignore[typeddict-item]
    if data.get("goal") is not None:
        import capo_wellarchitected.types.goal_summary

        out["goal"] = capo_wellarchitected.types.goal_summary._deserialize_json(
            data["goal"]
        )
    else:
        raise DeserializationError("CreateAgentGoalResponse.goal required")
    return out


def _redact_sensitive(value: CreateAgentGoalResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "goal" in value:
        import capo_wellarchitected.types.goal_summary

        out["goal"] = capo_wellarchitected.types.goal_summary._redact_sensitive(
            value["goal"]
        )
    return out
