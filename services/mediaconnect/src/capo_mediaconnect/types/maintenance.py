"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Maintenance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.maintenance_day


class Maintenance(TypedDict, closed=True):
    maintenance_day: NotRequired[
        "capo_mediaconnect.types.maintenance_day.MaintenanceDay"
    ]
    """<p> A day of a week when the maintenance will happen. Use Monday/Tuesday/Wednesday/Thursday/Friday/Saturday/Sunday.</p>"""
    maintenance_deadline: NotRequired["str"]
    """<p> The Maintenance has to be performed before this deadline in ISO UTC format. Example: 2021-01-30T08:30:00Z.</p>"""
    maintenance_scheduled_date: NotRequired["str"]
    """<p> A scheduled date in ISO UTC format when the maintenance will happen. Use YYYY-MM-DD format. Example: 2021-01-30.</p>"""
    maintenance_start_hour: NotRequired["str"]
    """<p> UTC time when the maintenance will happen. Use 24-hour HH:MM format. Minutes must be 00. Example: 13:00. The default value is 02:00.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Maintenance:
    out: Maintenance = {}  # type: ignore[typeddict-item]
    if data.get("maintenanceDay") is not None:
        import capo_mediaconnect.types.maintenance_day

        out["maintenance_day"] = (
            capo_mediaconnect.types.maintenance_day._deserialize_json(
                data["maintenanceDay"]
            )
        )
    if data.get("maintenanceDeadline") is not None:
        out["maintenance_deadline"] = data["maintenanceDeadline"]
    if data.get("maintenanceScheduledDate") is not None:
        out["maintenance_scheduled_date"] = data["maintenanceScheduledDate"]
    if data.get("maintenanceStartHour") is not None:
        out["maintenance_start_hour"] = data["maintenanceStartHour"]
    return out
