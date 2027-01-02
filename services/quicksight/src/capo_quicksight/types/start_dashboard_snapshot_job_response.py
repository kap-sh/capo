"""Generated from Smithy shape ``com.amazonaws.quicksight#StartDashboardSnapshotJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.non_empty_string
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.status_code


class StartDashboardSnapshotJobResponse(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the dashboard snapshot job.</p>"""
    snapshot_job_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the job. The job ID is set when you start a new job with a <code>StartDashboardSnapshotJob</code> API call.</p>"""
    request_id: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p> The Amazon Web Services request ID for this operation. </p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartDashboardSnapshotJobResponse:
    out: StartDashboardSnapshotJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("SnapshotJobId") is not None:
        out["snapshot_job_id"] = data["SnapshotJobId"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
