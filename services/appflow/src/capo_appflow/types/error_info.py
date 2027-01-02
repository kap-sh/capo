"""Generated from Smithy shape ``com.amazonaws.appflow#ErrorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.execution_message
    import capo_appflow.types.long


class ErrorInfo(TypedDict, closed=True):
    put_failures_count: NotRequired["capo_appflow.types.long.Long"]
    """<p> Specifies the failure count for the attempted flow. </p>"""
    execution_message: NotRequired[
        "capo_appflow.types.execution_message.ExecutionMessage"
    ]
    """<p> Specifies the error message that appears if a flow fails. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ErrorInfo:
    out: ErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("putFailuresCount") is not None:
        out["put_failures_count"] = data["putFailuresCount"]
    if data.get("executionMessage") is not None:
        out["execution_message"] = data["executionMessage"]
    return out
