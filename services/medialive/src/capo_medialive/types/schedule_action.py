"""Generated from Smithy shape ``com.amazonaws.medialive#ScheduleAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.schedule_action_settings
    import capo_medialive.types.schedule_action_start_settings


class ScheduleAction(TypedDict, closed=True):
    action_name: NotRequired["capo_medialive.types.__string.__string"]
    """The name of the action, must be unique within the schedule. This name provides the main reference to an action once it is added to the schedule. A name is unique if it is no longer in the schedule. The schedule is automatically cleaned up to remove actions with a start time of more than 1 hour ago (approximately) so at that point a name can be reused."""
    schedule_action_settings: NotRequired[
        "capo_medialive.types.schedule_action_settings.ScheduleActionSettings"
    ]
    """Settings for this schedule action."""
    schedule_action_start_settings: NotRequired[
        "capo_medialive.types.schedule_action_start_settings.ScheduleActionStartSettings"
    ]
    """The time for the action to start in the channel."""


# --- restJson1 ser/de ---
def _serialize_json(value: ScheduleAction) -> dict:
    out: dict = {}
    if "action_name" in value:
        out["actionName"] = value["action_name"]
    if "schedule_action_settings" in value:
        import capo_medialive.types.schedule_action_settings

        out["scheduleActionSettings"] = (
            capo_medialive.types.schedule_action_settings._serialize_json(
                value["schedule_action_settings"]
            )
        )
    if "schedule_action_start_settings" in value:
        import capo_medialive.types.schedule_action_start_settings

        out["scheduleActionStartSettings"] = (
            capo_medialive.types.schedule_action_start_settings._serialize_json(
                value["schedule_action_start_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ScheduleAction:
    out: ScheduleAction = {}  # type: ignore[typeddict-item]
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    if data.get("scheduleActionSettings") is not None:
        import capo_medialive.types.schedule_action_settings

        out["schedule_action_settings"] = (
            capo_medialive.types.schedule_action_settings._deserialize_json(
                data["scheduleActionSettings"]
            )
        )
    if data.get("scheduleActionStartSettings") is not None:
        import capo_medialive.types.schedule_action_start_settings

        out["schedule_action_start_settings"] = (
            capo_medialive.types.schedule_action_start_settings._deserialize_json(
                data["scheduleActionStartSettings"]
            )
        )
    return out
