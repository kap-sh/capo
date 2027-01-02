"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ServerDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.antipattern_report_status
    import capo_migrationhubstrategy.types.list_antipattern_severity_summary
    import capo_migrationhubstrategy.types.list_strategy_summary
    import capo_migrationhubstrategy.types.recommendation_set
    import capo_migrationhubstrategy.types.resource_id
    import capo_migrationhubstrategy.types.resource_name
    import capo_migrationhubstrategy.types.run_time_assessment_status
    import capo_migrationhubstrategy.types.s3_object
    import capo_migrationhubstrategy.types.server_error
    import capo_migrationhubstrategy.types.status_message
    import capo_migrationhubstrategy.types.string
    import capo_migrationhubstrategy.types.system_info
    import capo_migrationhubstrategy.types.time_stamp


class ServerDetail(TypedDict, closed=True):
    id: NotRequired["capo_migrationhubstrategy.types.resource_id.ResourceId"]
    """<p> The server ID. </p>"""
    name: NotRequired["capo_migrationhubstrategy.types.resource_name.ResourceName"]
    """<p> The name of the server. </p>"""
    recommendation_set: NotRequired[
        "capo_migrationhubstrategy.types.recommendation_set.RecommendationSet"
    ]
    """<p> A set of recommendations. </p>"""
    data_collection_status: NotRequired[
        "capo_migrationhubstrategy.types.run_time_assessment_status.RunTimeAssessmentStatus"
    ]
    """<p> The status of assessment for the server. </p>"""
    status_message: NotRequired[
        "capo_migrationhubstrategy.types.status_message.StatusMessage"
    ]
    """<p> A message about the status of data collection, which contains detailed descriptions of any error messages. </p>"""
    list_antipattern_severity_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_antipattern_severity_summary.ListAntipatternSeveritySummary"
    ]
    """<p> A list of anti-pattern severity summaries. </p>"""
    system_info: NotRequired["capo_migrationhubstrategy.types.system_info.SystemInfo"]
    """<p> System information about the server. </p>"""
    application_component_strategy_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_strategy_summary.ListStrategySummary"
    ]
    """<p> A list of strategy summaries. </p>"""
    antipattern_report_s3_object: NotRequired[
        "capo_migrationhubstrategy.types.s3_object.S3Object"
    ]
    """<p> The S3 bucket name and Amazon S3 key name for anti-pattern report. </p>"""
    antipattern_report_status: NotRequired[
        "capo_migrationhubstrategy.types.antipattern_report_status.AntipatternReportStatus"
    ]
    """<p> The status of the anti-pattern report generation. </p>"""
    antipattern_report_status_message: NotRequired[
        "capo_migrationhubstrategy.types.status_message.StatusMessage"
    ]
    """<p> A message about the status of the anti-pattern report generation. </p>"""
    server_type: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> The type of server. </p>"""
    last_analyzed_timestamp: NotRequired[
        "capo_migrationhubstrategy.types.time_stamp.TimeStamp"
    ]
    """<p> The timestamp of when the server was assessed. </p>"""
    server_error: NotRequired[
        "capo_migrationhubstrategy.types.server_error.ServerError"
    ]
    """<p>The error in server analysis.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServerDetail:
    out: ServerDetail = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("recommendationSet") is not None:
        import capo_migrationhubstrategy.types.recommendation_set

        out["recommendation_set"] = (
            capo_migrationhubstrategy.types.recommendation_set._deserialize_json(
                data["recommendationSet"]
            )
        )
    if data.get("dataCollectionStatus") is not None:
        out["data_collection_status"] = data["dataCollectionStatus"]
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("listAntipatternSeveritySummary") is not None:
        import capo_migrationhubstrategy.types.list_antipattern_severity_summary

        out["list_antipattern_severity_summary"] = (
            capo_migrationhubstrategy.types.list_antipattern_severity_summary._deserialize_json(
                data["listAntipatternSeveritySummary"]
            )
        )
    if data.get("systemInfo") is not None:
        import capo_migrationhubstrategy.types.system_info

        out["system_info"] = (
            capo_migrationhubstrategy.types.system_info._deserialize_json(
                data["systemInfo"]
            )
        )
    if data.get("applicationComponentStrategySummary") is not None:
        import capo_migrationhubstrategy.types.list_strategy_summary

        out["application_component_strategy_summary"] = (
            capo_migrationhubstrategy.types.list_strategy_summary._deserialize_json(
                data["applicationComponentStrategySummary"]
            )
        )
    if data.get("antipatternReportS3Object") is not None:
        import capo_migrationhubstrategy.types.s3_object

        out["antipattern_report_s3_object"] = (
            capo_migrationhubstrategy.types.s3_object._deserialize_json(
                data["antipatternReportS3Object"]
            )
        )
    if data.get("antipatternReportStatus") is not None:
        out["antipattern_report_status"] = data["antipatternReportStatus"]
    if data.get("antipatternReportStatusMessage") is not None:
        out["antipattern_report_status_message"] = data[
            "antipatternReportStatusMessage"
        ]
    if data.get("serverType") is not None:
        out["server_type"] = data["serverType"]
    if data.get("lastAnalyzedTimestamp") is not None:
        import capo_migrationhubstrategy.types.time_stamp

        out["last_analyzed_timestamp"] = (
            capo_migrationhubstrategy.types.time_stamp._deserialize_json(
                data["lastAnalyzedTimestamp"]
            )
        )
    if data.get("serverError") is not None:
        import capo_migrationhubstrategy.types.server_error

        out["server_error"] = (
            capo_migrationhubstrategy.types.server_error._deserialize_json(
                data["serverError"]
            )
        )
    return out
