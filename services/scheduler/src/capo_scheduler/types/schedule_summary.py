"""Generated from Smithy shape ``com.amazonaws.scheduler#ScheduleSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_scheduler.types.creation_date
    import capo_scheduler.types.last_modification_date
    import capo_scheduler.types.name
    import capo_scheduler.types.schedule_arn
    import capo_scheduler.types.schedule_group_name
    import capo_scheduler.types.schedule_state
    import capo_scheduler.types.target_summary


class ScheduleSummary(TypedDict, closed=True):
    arn: NotRequired["capo_scheduler.types.schedule_arn.ScheduleArn"]
    """<p>The Amazon Resource Name (ARN) of the schedule.</p>"""
    name: NotRequired["capo_scheduler.types.name.Name"]
    """<p>The name of the schedule.</p>"""
    group_name: NotRequired[
        "capo_scheduler.types.schedule_group_name.ScheduleGroupName"
    ]
    """<p>The name of the schedule group associated with this schedule.</p>"""
    state: NotRequired["capo_scheduler.types.schedule_state.ScheduleState"]
    """<p>Specifies whether the schedule is enabled or disabled.</p>"""
    creation_date: NotRequired["capo_scheduler.types.creation_date.CreationDate"]
    """<p>The time at which the schedule was created.</p>"""
    last_modification_date: NotRequired[
        "capo_scheduler.types.last_modification_date.LastModificationDate"
    ]
    """<p>The time at which the schedule was last modified.</p>"""
    target: NotRequired["capo_scheduler.types.target_summary.TargetSummary"]
    """<p>The schedule's target details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScheduleSummary:
    out: ScheduleSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("GroupName") is not None:
        out["group_name"] = data["GroupName"]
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
    if data.get("Target") is not None:
        import capo_scheduler.types.target_summary

        out["target"] = capo_scheduler.types.target_summary._deserialize_json(
            data["Target"]
        )
    return out
