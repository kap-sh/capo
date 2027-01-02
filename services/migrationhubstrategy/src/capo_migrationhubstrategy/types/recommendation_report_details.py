"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#RecommendationReportDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.recommendation_report_status
    import capo_migrationhubstrategy.types.recommendation_report_status_message
    import capo_migrationhubstrategy.types.recommendation_report_time_stamp
    import capo_migrationhubstrategy.types.s3_keys
    import capo_migrationhubstrategy.types.string


class RecommendationReportDetails(TypedDict, closed=True):
    status: NotRequired[
        "capo_migrationhubstrategy.types.recommendation_report_status.RecommendationReportStatus"
    ]
    """<p> The status of the recommendation report generation task. </p>"""
    status_message: NotRequired[
        "capo_migrationhubstrategy.types.recommendation_report_status_message.RecommendationReportStatusMessage"
    ]
    """<p> The status message for recommendation report generation. </p>"""
    start_time: NotRequired[
        "capo_migrationhubstrategy.types.recommendation_report_time_stamp.RecommendationReportTimeStamp"
    ]
    """<p> The time that the recommendation report generation task starts. </p>"""
    completion_time: NotRequired[
        "capo_migrationhubstrategy.types.recommendation_report_time_stamp.RecommendationReportTimeStamp"
    ]
    """<p> The time that the recommendation report generation task completes. </p>"""
    s3_bucket: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> The S3 bucket where the report file is located. </p>"""
    s3_keys: NotRequired["capo_migrationhubstrategy.types.s3_keys.S3Keys"]
    """<p> The Amazon S3 key name of the report file. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationReportDetails:
    out: RecommendationReportDetails = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("startTime") is not None:
        import capo_migrationhubstrategy.types.recommendation_report_time_stamp

        out["start_time"] = (
            capo_migrationhubstrategy.types.recommendation_report_time_stamp._deserialize_json(
                data["startTime"]
            )
        )
    if data.get("completionTime") is not None:
        import capo_migrationhubstrategy.types.recommendation_report_time_stamp

        out["completion_time"] = (
            capo_migrationhubstrategy.types.recommendation_report_time_stamp._deserialize_json(
                data["completionTime"]
            )
        )
    if data.get("s3Bucket") is not None:
        out["s3_bucket"] = data["s3Bucket"]
    if data.get("s3Keys") is not None:
        import capo_migrationhubstrategy.types.s3_keys

        out["s3_keys"] = capo_migrationhubstrategy.types.s3_keys._deserialize_json(
            data["s3Keys"]
        )
    return out
