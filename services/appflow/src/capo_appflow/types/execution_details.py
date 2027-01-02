"""Generated from Smithy shape ``com.amazonaws.appflow#ExecutionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.date
    import capo_appflow.types.execution_status
    import capo_appflow.types.most_recent_execution_message


class ExecutionDetails(TypedDict, closed=True):
    most_recent_execution_message: NotRequired[
        "capo_appflow.types.most_recent_execution_message.MostRecentExecutionMessage"
    ]
    """<p> Describes the details of the most recent flow run. </p>"""
    most_recent_execution_time: NotRequired["capo_appflow.types.date.Date"]
    """<p> Specifies the time of the most recent flow run. </p>"""
    most_recent_execution_status: NotRequired[
        "capo_appflow.types.execution_status.ExecutionStatus"
    ]
    """<p> Specifies the status of the most recent flow run. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExecutionDetails:
    out: ExecutionDetails = {}  # type: ignore[typeddict-item]
    if data.get("mostRecentExecutionMessage") is not None:
        out["most_recent_execution_message"] = data["mostRecentExecutionMessage"]
    if data.get("mostRecentExecutionTime") is not None:
        import capo_appflow.types.date

        out["most_recent_execution_time"] = capo_appflow.types.date._deserialize_json(
            data["mostRecentExecutionTime"]
        )
    if data.get("mostRecentExecutionStatus") is not None:
        import capo_appflow.types.execution_status

        out["most_recent_execution_status"] = (
            capo_appflow.types.execution_status._deserialize_json(
                data["mostRecentExecutionStatus"]
            )
        )
    return out
