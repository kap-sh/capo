"""Generated from Smithy shape ``com.amazonaws.cloudtrail#IngestionStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.date
    import capo_cloudtrail.types.error_message
    import capo_cloudtrail.types.uuid


class IngestionStatus(TypedDict, closed=True):
    latest_ingestion_success_time: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p>The time stamp of the most recent successful ingestion of events for the channel.</p>"""
    latest_ingestion_success_event_id: NotRequired["capo_cloudtrail.types.uuid.UUID"]
    """<p>The event ID of the most recent successful ingestion of events.</p>"""
    latest_ingestion_error_code: NotRequired[
        "capo_cloudtrail.types.error_message.ErrorMessage"
    ]
    """<p>The error code for the most recent failure to ingest events.</p>"""
    latest_ingestion_attempt_time: NotRequired["capo_cloudtrail.types.date.Date"]
    """<p>The time stamp of the most recent attempt to ingest events on the channel.</p>"""
    latest_ingestion_attempt_event_id: NotRequired["capo_cloudtrail.types.uuid.UUID"]
    """<p>The event ID of the most recent attempt to ingest events.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IngestionStatus:
    out: IngestionStatus = {}  # type: ignore[typeddict-item]
    if data.get("LatestIngestionSuccessTime") is not None:
        import capo_cloudtrail.types.date

        out["latest_ingestion_success_time"] = (
            capo_cloudtrail.types.date._deserialize_aws_json_1_1(
                data["LatestIngestionSuccessTime"]
            )
        )
    if data.get("LatestIngestionSuccessEventID") is not None:
        out["latest_ingestion_success_event_id"] = data["LatestIngestionSuccessEventID"]
    if data.get("LatestIngestionErrorCode") is not None:
        out["latest_ingestion_error_code"] = data["LatestIngestionErrorCode"]
    if data.get("LatestIngestionAttemptTime") is not None:
        import capo_cloudtrail.types.date

        out["latest_ingestion_attempt_time"] = (
            capo_cloudtrail.types.date._deserialize_aws_json_1_1(
                data["LatestIngestionAttemptTime"]
            )
        )
    if data.get("LatestIngestionAttemptEventID") is not None:
        out["latest_ingestion_attempt_event_id"] = data["LatestIngestionAttemptEventID"]
    return out
