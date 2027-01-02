"""Generated from Smithy shape ``com.amazonaws.quicksight#ListRefreshSchedulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.refresh_schedules
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListRefreshSchedulesResponse(TypedDict, closed=True):
    refresh_schedules: NotRequired[
        "capo_quicksight.types.refresh_schedules.RefreshSchedules"
    ]
    """<p>The list of refresh schedules for the dataset.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRefreshSchedulesResponse:
    out: ListRefreshSchedulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("RefreshSchedules") is not None:
        import capo_quicksight.types.refresh_schedules

        out["refresh_schedules"] = (
            capo_quicksight.types.refresh_schedules._deserialize_json(
                data["RefreshSchedules"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
