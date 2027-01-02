"""Generated from Smithy shape ``com.amazonaws.scheduler#GetScheduleGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_scheduler.types.creation_date
    import capo_scheduler.types.last_modification_date
    import capo_scheduler.types.schedule_group_arn
    import capo_scheduler.types.schedule_group_name
    import capo_scheduler.types.schedule_group_state


class GetScheduleGroupOutput(TypedDict, closed=True):
    arn: NotRequired["capo_scheduler.types.schedule_group_arn.ScheduleGroupArn"]
    """<p>The Amazon Resource Name (ARN) of the schedule group.</p>"""
    name: NotRequired["capo_scheduler.types.schedule_group_name.ScheduleGroupName"]
    """<p>The name of the schedule group.</p>"""
    state: NotRequired["capo_scheduler.types.schedule_group_state.ScheduleGroupState"]
    """<p>Specifies the state of the schedule group.</p>"""
    creation_date: NotRequired["capo_scheduler.types.creation_date.CreationDate"]
    """<p>The time at which the schedule group was created.</p>"""
    last_modification_date: NotRequired[
        "capo_scheduler.types.last_modification_date.LastModificationDate"
    ]
    """<p>The time at which the schedule group was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetScheduleGroupOutput:
    out: GetScheduleGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("CreationDate") is not None:
        import capo_scheduler.types.creation_date

        out["creation_date"] = capo_scheduler.types.creation_date._deserialize_json(
            data["CreationDate"]
        )
    if data.get("LastModificationDate") is not None:
        import capo_scheduler.types.last_modification_date

        out["last_modification_date"] = (
            capo_scheduler.types.last_modification_date._deserialize_json(
                data["LastModificationDate"]
            )
        )
    return out
