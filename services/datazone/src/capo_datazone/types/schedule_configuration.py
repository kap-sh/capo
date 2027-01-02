"""Generated from Smithy shape ``com.amazonaws.datazone#ScheduleConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.cron_string
    import capo_datazone.types.timezone


class ScheduleConfiguration(TypedDict, closed=True):
    timezone: NotRequired["capo_datazone.types.timezone.Timezone"]
    """<p>The timezone of the data source run. </p>"""
    schedule: NotRequired["capo_datazone.types.cron_string.CronString"]
    """<p>The schedule of the data source runs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScheduleConfiguration) -> dict:
    out: dict = {}
    if "timezone" in value:
        import capo_datazone.types.timezone

        out["timezone"] = capo_datazone.types.timezone._serialize_json(
            value["timezone"]
        )
    if "schedule" in value:
        out["schedule"] = value["schedule"]
    return out


def _deserialize_json(data: dict) -> ScheduleConfiguration:
    out: ScheduleConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("timezone") is not None:
        import capo_datazone.types.timezone

        out["timezone"] = capo_datazone.types.timezone._deserialize_json(
            data["timezone"]
        )
    if data.get("schedule") is not None:
        out["schedule"] = data["schedule"]
    return out
