"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AssessmentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.antipattern_report_status
    import capo_migrationhubstrategy.types.list_antipattern_severity_summary
    import capo_migrationhubstrategy.types.list_application_component_status_summary
    import capo_migrationhubstrategy.types.list_application_component_summary
    import capo_migrationhubstrategy.types.list_server_status_summary
    import capo_migrationhubstrategy.types.list_server_summary
    import capo_migrationhubstrategy.types.list_strategy_summary
    import capo_migrationhubstrategy.types.s3_object
    import capo_migrationhubstrategy.types.status_message
    import capo_migrationhubstrategy.types.time_stamp


class AssessmentSummary(TypedDict, closed=True):
    list_server_strategy_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_strategy_summary.ListStrategySummary"
    ]
    """<p> List of ServerStrategySummary. </p>"""
    list_application_component_strategy_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_strategy_summary.ListStrategySummary"
    ]
    """<p> List of ApplicationComponentStrategySummary. </p>"""
    list_antipattern_severity_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_antipattern_severity_summary.ListAntipatternSeveritySummary"
    ]
    """<p> List of AntipatternSeveritySummary. </p>"""
    list_application_component_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_application_component_summary.ListApplicationComponentSummary"
    ]
    """<p> List of ApplicationComponentSummary. </p>"""
    list_server_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_server_summary.ListServerSummary"
    ]
    """<p> List of ServerSummary. </p>"""
    antipattern_report_s3_object: NotRequired[
        "capo_migrationhubstrategy.types.s3_object.S3Object"
    ]
    """<p> The Amazon S3 object containing the anti-pattern report. </p>"""
    antipattern_report_status: NotRequired[
        "capo_migrationhubstrategy.types.antipattern_report_status.AntipatternReportStatus"
    ]
    """<p> The status of the anti-pattern report. </p>"""
    antipattern_report_status_message: NotRequired[
        "capo_migrationhubstrategy.types.status_message.StatusMessage"
    ]
    """<p> The status message of the anti-pattern report. </p>"""
    last_analyzed_timestamp: NotRequired[
        "capo_migrationhubstrategy.types.time_stamp.TimeStamp"
    ]
    """<p> The time the assessment was performed. </p>"""
    list_application_component_status_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_application_component_status_summary.ListApplicationComponentStatusSummary"
    ]
    """<p>List of status summaries of the analyzed application components.</p>"""
    list_server_status_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_server_status_summary.ListServerStatusSummary"
    ]
    """<p>List of status summaries of the analyzed servers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssessmentSummary:
    out: AssessmentSummary = {}  # type: ignore[typeddict-item]
    if data.get("listServerStrategySummary") is not None:
        import capo_migrationhubstrategy.types.list_strategy_summary

        out["list_server_strategy_summary"] = (
            capo_migrationhubstrategy.types.list_strategy_summary._deserialize_json(
                data["listServerStrategySummary"]
            )
        )
    if data.get("listApplicationComponentStrategySummary") is not None:
        import capo_migrationhubstrategy.types.list_strategy_summary

        out["list_application_component_strategy_summary"] = (
            capo_migrationhubstrategy.types.list_strategy_summary._deserialize_json(
                data["listApplicationComponentStrategySummary"]
            )
        )
    if data.get("listAntipatternSeveritySummary") is not None:
        import capo_migrationhubstrategy.types.list_antipattern_severity_summary

        out["list_antipattern_severity_summary"] = (
            capo_migrationhubstrategy.types.list_antipattern_severity_summary._deserialize_json(
                data["listAntipatternSeveritySummary"]
            )
        )
    if data.get("listApplicationComponentSummary") is not None:
        import capo_migrationhubstrategy.types.list_application_component_summary

        out["list_application_component_summary"] = (
            capo_migrationhubstrategy.types.list_application_component_summary._deserialize_json(
                data["listApplicationComponentSummary"]
            )
        )
    if data.get("listServerSummary") is not None:
        import capo_migrationhubstrategy.types.list_server_summary

        out["list_server_summary"] = (
            capo_migrationhubstrategy.types.list_server_summary._deserialize_json(
                data["listServerSummary"]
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
    if data.get("lastAnalyzedTimestamp") is not None:
        import capo_migrationhubstrategy.types.time_stamp

        out["last_analyzed_timestamp"] = (
            capo_migrationhubstrategy.types.time_stamp._deserialize_json(
                data["lastAnalyzedTimestamp"]
            )
        )
    if data.get("listApplicationComponentStatusSummary") is not None:
        import capo_migrationhubstrategy.types.list_application_component_status_summary

        out["list_application_component_status_summary"] = (
            capo_migrationhubstrategy.types.list_application_component_status_summary._deserialize_json(
                data["listApplicationComponentStatusSummary"]
            )
        )
    if data.get("listServerStatusSummary") is not None:
        import capo_migrationhubstrategy.types.list_server_status_summary

        out["list_server_status_summary"] = (
            capo_migrationhubstrategy.types.list_server_status_summary._deserialize_json(
                data["listServerStatusSummary"]
            )
        )
    return out
