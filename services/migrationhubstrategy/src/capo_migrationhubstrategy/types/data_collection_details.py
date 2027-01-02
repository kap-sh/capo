"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#DataCollectionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.assessment_status
    import capo_migrationhubstrategy.types.assessment_status_message
    import capo_migrationhubstrategy.types.integer
    import capo_migrationhubstrategy.types.time_stamp


class DataCollectionDetails(TypedDict, closed=True):
    status: NotRequired[
        "capo_migrationhubstrategy.types.assessment_status.AssessmentStatus"
    ]
    """<p> The status of the assessment. </p>"""
    servers: NotRequired["capo_migrationhubstrategy.types.integer.Integer"]
    """<p> The total number of servers in the assessment. </p>"""
    failed: NotRequired["capo_migrationhubstrategy.types.integer.Integer"]
    """<p> The number of failed servers in the assessment. </p>"""
    success: NotRequired["capo_migrationhubstrategy.types.integer.Integer"]
    """<p> The number of successful servers in the assessment. </p>"""
    in_progress: NotRequired["capo_migrationhubstrategy.types.integer.Integer"]
    """<p> The number of servers with the assessment status <code>IN_PROGESS</code>. </p>"""
    start_time: NotRequired["capo_migrationhubstrategy.types.time_stamp.TimeStamp"]
    """<p> The start time of assessment. </p>"""
    completion_time: NotRequired["capo_migrationhubstrategy.types.time_stamp.TimeStamp"]
    """<p> The time the assessment completes. </p>"""
    status_message: NotRequired[
        "capo_migrationhubstrategy.types.assessment_status_message.AssessmentStatusMessage"
    ]
    """<p>The status message of the assessment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataCollectionDetails:
    out: DataCollectionDetails = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("servers") is not None:
        out["servers"] = data["servers"]
    if data.get("failed") is not None:
        out["failed"] = data["failed"]
    if data.get("success") is not None:
        out["success"] = data["success"]
    if data.get("inProgress") is not None:
        out["in_progress"] = data["inProgress"]
    if data.get("startTime") is not None:
        import capo_migrationhubstrategy.types.time_stamp

        out["start_time"] = (
            capo_migrationhubstrategy.types.time_stamp._deserialize_json(
                data["startTime"]
            )
        )
    if data.get("completionTime") is not None:
        import capo_migrationhubstrategy.types.time_stamp

        out["completion_time"] = (
            capo_migrationhubstrategy.types.time_stamp._deserialize_json(
                data["completionTime"]
            )
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    return out
