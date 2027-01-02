"""Generated from Smithy shape ``com.amazonaws.mediaconnect#MaintenanceSchedule``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError
from capo_mediaconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mediaconnect.types.window_maintenance_schedule


class MaintenanceScheduleWindowMember(TypedDict, closed=True):
    Window: (
        "capo_mediaconnect.types.window_maintenance_schedule.WindowMaintenanceSchedule"
    )


MaintenanceSchedule: TypeAlias = MaintenanceScheduleWindowMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MaintenanceSchedule:
    if data.get("window") is not None:
        import capo_mediaconnect.types.window_maintenance_schedule

        return {
            "Window": capo_mediaconnect.types.window_maintenance_schedule._deserialize_json(
                data["window"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("MaintenanceSchedule: no recognized variant key")
