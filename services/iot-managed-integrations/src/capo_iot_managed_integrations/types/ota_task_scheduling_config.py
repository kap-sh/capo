"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#OtaTaskSchedulingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.end_time
    import capo_iot_managed_integrations.types.schedule_maintenance_window_list
    import capo_iot_managed_integrations.types.schedule_start_time
    import capo_iot_managed_integrations.types.scheduling_config_end_behavior


class OtaTaskSchedulingConfig(TypedDict, closed=True):
    end_behavior: NotRequired[
        "capo_iot_managed_integrations.types.scheduling_config_end_behavior.SchedulingConfigEndBehavior"
    ]
    """<p>Specifies the end behavior for all task executions after a task reaches the selected <code>endTime</code>. If <code>endTime</code> is not selected when creating the task, then <code>endBehavior</code> does not apply.</p>"""
    end_time: NotRequired["capo_iot_managed_integrations.types.end_time.EndTime"]
    """<p>The time an over-the-air (OTA) task will stop.</p>"""
    maintenance_windows: NotRequired[
        "capo_iot_managed_integrations.types.schedule_maintenance_window_list.ScheduleMaintenanceWindowList"
    ]
    """<p>Maintenance window list for over-the-air (OTA) task scheduling config.</p>"""
    start_time: NotRequired[
        "capo_iot_managed_integrations.types.schedule_start_time.ScheduleStartTime"
    ]
    """<p>The time an over-the-air (OTA) task will start.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OtaTaskSchedulingConfig) -> dict:
    out: dict = {}
    if "end_behavior" in value:
        import capo_iot_managed_integrations.types.scheduling_config_end_behavior

        out["EndBehavior"] = (
            capo_iot_managed_integrations.types.scheduling_config_end_behavior._serialize_json(
                value["end_behavior"]
            )
        )
    if "end_time" in value:
        out["EndTime"] = value["end_time"]
    if "maintenance_windows" in value:
        import capo_iot_managed_integrations.types.schedule_maintenance_window_list

        out["MaintenanceWindows"] = (
            capo_iot_managed_integrations.types.schedule_maintenance_window_list._serialize_json(
                value["maintenance_windows"]
            )
        )
    if "start_time" in value:
        out["StartTime"] = value["start_time"]
    return out


def _deserialize_json(data: dict) -> OtaTaskSchedulingConfig:
    out: OtaTaskSchedulingConfig = {}  # type: ignore[typeddict-item]
    if data.get("EndBehavior") is not None:
        import capo_iot_managed_integrations.types.scheduling_config_end_behavior

        out["end_behavior"] = (
            capo_iot_managed_integrations.types.scheduling_config_end_behavior._deserialize_json(
                data["EndBehavior"]
            )
        )
    if data.get("EndTime") is not None:
        out["end_time"] = data["EndTime"]
    if data.get("MaintenanceWindows") is not None:
        import capo_iot_managed_integrations.types.schedule_maintenance_window_list

        out["maintenance_windows"] = (
            capo_iot_managed_integrations.types.schedule_maintenance_window_list._deserialize_json(
                data["MaintenanceWindows"]
            )
        )
    if data.get("StartTime") is not None:
        out["start_time"] = data["StartTime"]
    return out
