"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateMaintenance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.maintenance_day


class UpdateMaintenance(TypedDict, closed=True):
    maintenance_day: NotRequired[
        "capo_mediaconnect.types.maintenance_day.MaintenanceDay"
    ]
    """<p> A day of a week when the maintenance will happen.</p>"""
    maintenance_scheduled_date: NotRequired["str"]
    """<p> A scheduled date in ISO UTC format when the maintenance will happen. Use YYYY-MM-DD format. Example: 2021-01-30.</p>"""
    maintenance_start_hour: NotRequired["str"]
    """<p> UTC time when the maintenance will happen. Use 24-hour HH:MM format. Minutes must be 00. Example: 13:00. The default value is 02:00.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMaintenance) -> dict:
    out: dict = {}
    if "maintenance_day" in value:
        import capo_mediaconnect.types.maintenance_day

        out["maintenanceDay"] = capo_mediaconnect.types.maintenance_day._serialize_json(
            value["maintenance_day"]
        )
    if "maintenance_scheduled_date" in value:
        out["maintenanceScheduledDate"] = value["maintenance_scheduled_date"]
    if "maintenance_start_hour" in value:
        out["maintenanceStartHour"] = value["maintenance_start_hour"]
    return out
