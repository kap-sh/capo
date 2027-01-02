"""Generated from Smithy shape ``com.amazonaws.scheduler#GetScheduleGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_scheduler.types.schedule_group_name


class GetScheduleGroupInput(TypedDict, closed=True):
    name: "capo_scheduler.types.schedule_group_name.ScheduleGroupName"
    """<p>The name of the schedule group to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetScheduleGroupInput) -> dict:
    out: dict = {}
    return out
