"""Generated from Smithy shape ``com.amazonaws.m2#PendingMaintenance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.maintenance_schedule


class PendingMaintenance(TypedDict, closed=True):
    schedule: NotRequired["capo_m2.types.maintenance_schedule.MaintenanceSchedule"]
    """<p>The maintenance schedule for the runtime engine version.</p>"""
    engine_version: NotRequired["str"]
    """<p>The specific runtime engine that the maintenance schedule applies to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PendingMaintenance:
    out: PendingMaintenance = {}  # type: ignore[typeddict-item]
    if data.get("schedule") is not None:
        import capo_m2.types.maintenance_schedule

        out["schedule"] = capo_m2.types.maintenance_schedule._deserialize_json(
            data["schedule"]
        )
    if data.get("engineVersion") is not None:
        out["engine_version"] = data["engineVersion"]
    return out
