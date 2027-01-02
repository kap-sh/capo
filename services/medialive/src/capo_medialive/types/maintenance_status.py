"""Generated from Smithy shape ``com.amazonaws.medialive#MaintenanceStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.maintenance_day


class MaintenanceStatus(TypedDict, closed=True):
    maintenance_day: NotRequired["capo_medialive.types.maintenance_day.MaintenanceDay"]
    """The currently selected maintenance day."""
    maintenance_deadline: NotRequired["capo_medialive.types.__string.__string"]
    """Maintenance is required by the displayed date and time. Date and time is in ISO."""
    maintenance_scheduled_date: NotRequired["capo_medialive.types.__string.__string"]
    """The currently scheduled maintenance date and time. Date and time is in ISO."""
    maintenance_start_time: NotRequired["capo_medialive.types.__string.__string"]
    """The currently selected maintenance start time. Time is in UTC."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MaintenanceStatus:
    out: MaintenanceStatus = {}  # type: ignore[typeddict-item]
    if data.get("maintenanceDay") is not None:
        import capo_medialive.types.maintenance_day

        out["maintenance_day"] = capo_medialive.types.maintenance_day._deserialize_json(
            data["maintenanceDay"]
        )
    if data.get("maintenanceDeadline") is not None:
        out["maintenance_deadline"] = data["maintenanceDeadline"]
    if data.get("maintenanceScheduledDate") is not None:
        out["maintenance_scheduled_date"] = data["maintenanceScheduledDate"]
    if data.get("maintenanceStartTime") is not None:
        out["maintenance_start_time"] = data["maintenanceStartTime"]
    return out
