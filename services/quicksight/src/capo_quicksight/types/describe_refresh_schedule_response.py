"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeRefreshScheduleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.refresh_schedule
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeRefreshScheduleResponse(TypedDict, closed=True):
    refresh_schedule: NotRequired[
        "capo_quicksight.types.refresh_schedule.RefreshSchedule"
    ]
    """<p>The refresh schedule.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the refresh schedule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRefreshScheduleResponse:
    out: DescribeRefreshScheduleResponse = {}  # type: ignore[typeddict-item]
    if data.get("RefreshSchedule") is not None:
        import capo_quicksight.types.refresh_schedule

        out["refresh_schedule"] = (
            capo_quicksight.types.refresh_schedule._deserialize_json(
                data["RefreshSchedule"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
