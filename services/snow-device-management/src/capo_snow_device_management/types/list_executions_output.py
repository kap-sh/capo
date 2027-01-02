"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#ListExecutionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snow_device_management.types.execution_summary_list
    import capo_snow_device_management.types.next_token


class ListExecutionsOutput(TypedDict, closed=True):
    executions: NotRequired[
        "capo_snow_device_management.types.execution_summary_list.ExecutionSummaryList"
    ]
    """<p>A list of executions. Each execution contains the task ID, the device that the task is executing on, the execution ID, and the status of the execution.</p>"""
    next_token: NotRequired["capo_snow_device_management.types.next_token.NextToken"]
    """<p>A pagination token to continue to the next page of executions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListExecutionsOutput:
    out: ListExecutionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("executions") is not None:
        import capo_snow_device_management.types.execution_summary_list

        out["executions"] = (
            capo_snow_device_management.types.execution_summary_list._deserialize_json(
                data["executions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
