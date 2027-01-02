"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#DescribeExecutionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_snow_device_management.types.execution_id
    import capo_snow_device_management.types.execution_state
    import capo_snow_device_management.types.managed_device_id
    import capo_snow_device_management.types.task_id


class DescribeExecutionOutput(TypedDict, closed=True):
    task_id: NotRequired["capo_snow_device_management.types.task_id.TaskId"]
    """<p>The ID of the task being executed on the device.</p>"""
    execution_id: NotRequired[
        "capo_snow_device_management.types.execution_id.ExecutionId"
    ]
    """<p>The ID of the execution.</p>"""
    managed_device_id: NotRequired[
        "capo_snow_device_management.types.managed_device_id.ManagedDeviceId"
    ]
    """<p>The ID of the managed device that the task is being executed on.</p>"""
    state: NotRequired[
        "capo_snow_device_management.types.execution_state.ExecutionState"
    ]
    """<p>The current state of the execution.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>When the execution began.</p>"""
    last_updated_at: NotRequired["datetime.datetime"]
    """<p>When the status of the execution was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeExecutionOutput:
    out: DescribeExecutionOutput = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("executionId") is not None:
        out["execution_id"] = data["executionId"]
    if data.get("managedDeviceId") is not None:
        out["managed_device_id"] = data["managedDeviceId"]
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("startedAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["started_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["startedAt"]
            )
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_snow_device_management.types._prelude.timestamp

        out["last_updated_at"] = (
            capo_snow_device_management.types._prelude.timestamp._deserialize_json(
                data["lastUpdatedAt"]
            )
        )
    return out
