"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#DescribeExecutionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.managed_device_id
    import capo_snow_device_management.types.task_id


class DescribeExecutionInput(TypedDict, closed=True):
    task_id: "capo_snow_device_management.types.task_id.TaskId"
    """<p>The ID of the task that the action is describing.</p>"""
    managed_device_id: (
        "capo_snow_device_management.types.managed_device_id.ManagedDeviceId"
    )
    """<p>The ID of the managed device.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeExecutionInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeExecutionInput:
    out: DescribeExecutionInput = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    else:
        out["task_id"] = ""
    if data.get("managedDeviceId") is not None:
        out["managed_device_id"] = data["managedDeviceId"]
    else:
        out["managed_device_id"] = ""
    return out
