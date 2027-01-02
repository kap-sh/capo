"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolNetworkOperationTaskDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_tnb.types.error_info
    import capo_tnb.types.string_map
    import capo_tnb.types.task_status


class GetSolNetworkOperationTaskDetails(TypedDict, closed=True):
    task_name: NotRequired["str"]
    """<p>Task name.</p>"""
    task_context: NotRequired["capo_tnb.types.string_map.StringMap"]
    """<p>Context for the network operation task.</p>"""
    task_error_details: NotRequired["capo_tnb.types.error_info.ErrorInfo"]
    """<p>Task error details.</p>"""
    task_status: NotRequired["capo_tnb.types.task_status.TaskStatus"]
    """<p>Task status.</p>"""
    task_start_time: NotRequired["datetime.datetime"]
    """<p>Task start time.</p>"""
    task_end_time: NotRequired["datetime.datetime"]
    """<p>Task end time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSolNetworkOperationTaskDetails:
    out: GetSolNetworkOperationTaskDetails = {}  # type: ignore[typeddict-item]
    if data.get("taskName") is not None:
        out["task_name"] = data["taskName"]
    if data.get("taskContext") is not None:
        import capo_tnb.types.string_map

        out["task_context"] = capo_tnb.types.string_map._deserialize_json(
            data["taskContext"]
        )
    if data.get("taskErrorDetails") is not None:
        import capo_tnb.types.error_info

        out["task_error_details"] = capo_tnb.types.error_info._deserialize_json(
            data["taskErrorDetails"]
        )
    if data.get("taskStatus") is not None:
        import capo_tnb.types.task_status

        out["task_status"] = capo_tnb.types.task_status._deserialize_json(
            data["taskStatus"]
        )
    if data.get("taskStartTime") is not None:
        import datetime

        out["task_start_time"] = datetime.datetime.fromisoformat(
            data["taskStartTime"].replace("Z", "+00:00")
        )
    if data.get("taskEndTime") is not None:
        import datetime

        out["task_end_time"] = datetime.datetime.fromisoformat(
            data["taskEndTime"].replace("Z", "+00:00")
        )
    return out
