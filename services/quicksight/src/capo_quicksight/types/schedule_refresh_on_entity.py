"""Generated from Smithy shape ``com.amazonaws.quicksight#ScheduleRefreshOnEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.day_of_month
    import capo_quicksight.types.day_of_week


class ScheduleRefreshOnEntity(TypedDict, closed=True):
    day_of_week: NotRequired["capo_quicksight.types.day_of_week.DayOfWeek"]
    """<p>The day of the week that you want to schedule a refresh on.</p>"""
    day_of_month: NotRequired["capo_quicksight.types.day_of_month.DayOfMonth"]
    """<p>The day of the month that you want to schedule refresh on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScheduleRefreshOnEntity) -> dict:
    out: dict = {}
    if "day_of_week" in value:
        import capo_quicksight.types.day_of_week

        out["DayOfWeek"] = capo_quicksight.types.day_of_week._serialize_json(
            value["day_of_week"]
        )
    if "day_of_month" in value:
        out["DayOfMonth"] = value["day_of_month"]
    return out


def _deserialize_json(data: dict) -> ScheduleRefreshOnEntity:
    out: ScheduleRefreshOnEntity = {}  # type: ignore[typeddict-item]
    if data.get("DayOfWeek") is not None:
        import capo_quicksight.types.day_of_week

        out["day_of_week"] = capo_quicksight.types.day_of_week._deserialize_json(
            data["DayOfWeek"]
        )
    if data.get("DayOfMonth") is not None:
        out["day_of_month"] = data["DayOfMonth"]
    return out
