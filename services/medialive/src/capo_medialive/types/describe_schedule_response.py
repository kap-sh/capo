"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeScheduleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_schedule_action
    import capo_medialive.types.__string


class DescribeScheduleResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """The next token; for use in pagination."""
    schedule_actions: NotRequired[
        "capo_medialive.types.__list_of_schedule_action.__listOfScheduleAction"
    ]
    """The list of actions in the schedule."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeScheduleResponse:
    out: DescribeScheduleResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("scheduleActions") is not None:
        import capo_medialive.types.__list_of_schedule_action

        out["schedule_actions"] = (
            capo_medialive.types.__list_of_schedule_action._deserialize_json(
                data["scheduleActions"]
            )
        )
    return out
