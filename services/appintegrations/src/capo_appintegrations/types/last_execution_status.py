"""Generated from Smithy shape ``com.amazonaws.appintegrations#LastExecutionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.execution_status
    import capo_appintegrations.types.non_blank_string


class LastExecutionStatus(TypedDict, closed=True):
    execution_status: NotRequired[
        "capo_appintegrations.types.execution_status.ExecutionStatus"
    ]
    """<p>The job status enum string.</p>"""
    status_message: NotRequired[
        "capo_appintegrations.types.non_blank_string.NonBlankString"
    ]
    """<p>The status message of a job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LastExecutionStatus:
    out: LastExecutionStatus = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionStatus") is not None:
        import capo_appintegrations.types.execution_status

        out["execution_status"] = (
            capo_appintegrations.types.execution_status._deserialize_json(
                data["ExecutionStatus"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
