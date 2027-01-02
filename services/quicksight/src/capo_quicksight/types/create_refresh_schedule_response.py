"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateRefreshScheduleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class CreateRefreshScheduleResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    schedule_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The ID of the refresh schedule.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the refresh schedule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRefreshScheduleResponse:
    out: CreateRefreshScheduleResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("ScheduleId") is not None:
        out["schedule_id"] = data["ScheduleId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
