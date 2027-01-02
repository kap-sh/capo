"""Generated from Smithy shape ``com.amazonaws.devopsagent#GoalScheduleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.scheduler_state


class GoalScheduleInput(TypedDict, closed=True):
    state: "capo_devops_agent.types.scheduler_state.SchedulerState"
    """<p>Whether the schedule is enabled or disabled</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GoalScheduleInput) -> dict:
    out: dict = {}
    import capo_devops_agent.types.scheduler_state

    out["state"] = capo_devops_agent.types.scheduler_state._serialize_json(
        value["state"]
    )
    return out
