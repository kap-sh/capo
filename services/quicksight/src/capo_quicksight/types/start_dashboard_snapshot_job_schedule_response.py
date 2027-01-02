"""Generated from Smithy shape ``com.amazonaws.quicksight#StartDashboardSnapshotJobScheduleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.non_empty_string
    import capo_quicksight.types.status_code


class StartDashboardSnapshotJobScheduleResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p> The Amazon Web Services request ID for this operation. </p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartDashboardSnapshotJobScheduleResponse:
    out: StartDashboardSnapshotJobScheduleResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
