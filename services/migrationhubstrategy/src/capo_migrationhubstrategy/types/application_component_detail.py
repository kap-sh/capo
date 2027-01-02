"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ApplicationComponentDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.antipattern_report_status
    import capo_migrationhubstrategy.types.app_type
    import capo_migrationhubstrategy.types.app_unit_error
    import capo_migrationhubstrategy.types.boolean
    import capo_migrationhubstrategy.types.database_config_detail
    import capo_migrationhubstrategy.types.inclusion_status
    import capo_migrationhubstrategy.types.list_antipattern_severity_summary
    import capo_migrationhubstrategy.types.recommendation_set
    import capo_migrationhubstrategy.types.resource_id
    import capo_migrationhubstrategy.types.resource_name
    import capo_migrationhubstrategy.types.resource_sub_type
    import capo_migrationhubstrategy.types.result_list
    import capo_migrationhubstrategy.types.runtime_analysis_status
    import capo_migrationhubstrategy.types.s3_object
    import capo_migrationhubstrategy.types.server_id
    import capo_migrationhubstrategy.types.source_code_repositories
    import capo_migrationhubstrategy.types.src_code_or_db_analysis_status
    import capo_migrationhubstrategy.types.status_message
    import capo_migrationhubstrategy.types.string
    import capo_migrationhubstrategy.types.time_stamp


class ApplicationComponentDetail(TypedDict, closed=True):
    id: NotRequired["capo_migrationhubstrategy.types.resource_id.ResourceId"]
    """<p> The ID of the application component. </p>"""
    name: NotRequired["capo_migrationhubstrategy.types.resource_name.ResourceName"]
    """<p> The name of application component. </p>"""
    recommendation_set: NotRequired[
        "capo_migrationhubstrategy.types.recommendation_set.RecommendationSet"
    ]
    """<p> The top recommendation set for the application component. </p>"""
    analysis_status: NotRequired[
        "capo_migrationhubstrategy.types.src_code_or_db_analysis_status.SrcCodeOrDbAnalysisStatus"
    ]
    """<p> The status of analysis, if the application component has source code or an associated database. </p>"""
    status_message: NotRequired[
        "capo_migrationhubstrategy.types.status_message.StatusMessage"
    ]
    """<p> A detailed description of the analysis status and any failure message. </p>"""
    list_antipattern_severity_summary: NotRequired[
        "capo_migrationhubstrategy.types.list_antipattern_severity_summary.ListAntipatternSeveritySummary"
    ]
    """<p> A list of anti-pattern severity summaries. </p>"""
    database_config_detail: NotRequired[
        "capo_migrationhubstrategy.types.database_config_detail.DatabaseConfigDetail"
    ]
    """<p> Configuration details for the database associated with the application component. </p>"""
    source_code_repositories: NotRequired[
        "capo_migrationhubstrategy.types.source_code_repositories.SourceCodeRepositories"
    ]
    """<p> Details about the source code repository associated with the application component. </p>"""
    app_type: NotRequired["capo_migrationhubstrategy.types.app_type.AppType"]
    """<p> The type of application component. </p>"""
    resource_sub_type: NotRequired[
        "capo_migrationhubstrategy.types.resource_sub_type.ResourceSubType"
    ]
    """<p> The application component subtype.</p>"""
    inclusion_status: NotRequired[
        "capo_migrationhubstrategy.types.inclusion_status.InclusionStatus"
    ]
    """<p> Indicates whether the application component has been included for server recommendation or not. </p>"""
    antipattern_report_s3_object: NotRequired[
        "capo_migrationhubstrategy.types.s3_object.S3Object"
    ]
    """<p> The S3 bucket name and the Amazon S3 key name for the anti-pattern report. </p>"""
    antipattern_report_status: NotRequired[
        "capo_migrationhubstrategy.types.antipattern_report_status.AntipatternReportStatus"
    ]
    """<p> The status of the anti-pattern report generation.</p>"""
    antipattern_report_status_message: NotRequired[
        "capo_migrationhubstrategy.types.status_message.StatusMessage"
    ]
    """<p> The status message for the anti-pattern. </p>"""
    os_version: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> OS version. </p>"""
    os_driver: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> OS driver. </p>"""
    last_analyzed_timestamp: NotRequired[
        "capo_migrationhubstrategy.types.time_stamp.TimeStamp"
    ]
    """<p> The timestamp of when the application component was assessed. </p>"""
    associated_server_id: NotRequired[
        "capo_migrationhubstrategy.types.server_id.ServerId"
    ]
    """<p> The ID of the server that the application component is running on. </p>"""
    more_server_association_exists: NotRequired[
        "capo_migrationhubstrategy.types.boolean.Boolean"
    ]
    """<p> Set to true if the application component is running on multiple servers.</p>"""
    runtime_status: NotRequired[
        "capo_migrationhubstrategy.types.runtime_analysis_status.RuntimeAnalysisStatus"
    ]
    """<p>The status of the application unit.</p>"""
    runtime_status_message: NotRequired[
        "capo_migrationhubstrategy.types.status_message.StatusMessage"
    ]
    """<p>The status message for the application unit.</p>"""
    app_unit_error: NotRequired[
        "capo_migrationhubstrategy.types.app_unit_error.AppUnitError"
    ]
    """<p>The error in the analysis of the source code or database.</p>"""
    result_list: NotRequired["capo_migrationhubstrategy.types.result_list.ResultList"]
    """<p>A list of the analysis results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationComponentDetail:
    out: ApplicationComponentDetail = {}  # type: ignore[typeddict-item]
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
    if data.get("analysisStatus") is not None:
        out["analysis_status"] = data["analysisStatus"]
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("listAntipatternSeveritySummary") is not None:
        import capo_migrationhubstrategy.types.list_antipattern_severity_summary

        out["list_antipattern_severity_summary"] = (
            capo_migrationhubstrategy.types.list_antipattern_severity_summary._deserialize_json(
                data["listAntipatternSeveritySummary"]
            )
        )
    if data.get("databaseConfigDetail") is not None:
        import capo_migrationhubstrategy.types.database_config_detail

        out["database_config_detail"] = (
            capo_migrationhubstrategy.types.database_config_detail._deserialize_json(
                data["databaseConfigDetail"]
            )
        )
    if data.get("sourceCodeRepositories") is not None:
        import capo_migrationhubstrategy.types.source_code_repositories

        out["source_code_repositories"] = (
            capo_migrationhubstrategy.types.source_code_repositories._deserialize_json(
                data["sourceCodeRepositories"]
            )
        )
    if data.get("appType") is not None:
        out["app_type"] = data["appType"]
    if data.get("resourceSubType") is not None:
        out["resource_sub_type"] = data["resourceSubType"]
    if data.get("inclusionStatus") is not None:
        out["inclusion_status"] = data["inclusionStatus"]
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
    if data.get("osVersion") is not None:
        out["os_version"] = data["osVersion"]
    if data.get("osDriver") is not None:
        out["os_driver"] = data["osDriver"]
    if data.get("lastAnalyzedTimestamp") is not None:
        import capo_migrationhubstrategy.types.time_stamp

        out["last_analyzed_timestamp"] = (
            capo_migrationhubstrategy.types.time_stamp._deserialize_json(
                data["lastAnalyzedTimestamp"]
            )
        )
    if data.get("associatedServerId") is not None:
        out["associated_server_id"] = data["associatedServerId"]
    if data.get("moreServerAssociationExists") is not None:
        out["more_server_association_exists"] = data["moreServerAssociationExists"]
    if data.get("runtimeStatus") is not None:
        out["runtime_status"] = data["runtimeStatus"]
    if data.get("runtimeStatusMessage") is not None:
        out["runtime_status_message"] = data["runtimeStatusMessage"]
    if data.get("appUnitError") is not None:
        import capo_migrationhubstrategy.types.app_unit_error

        out["app_unit_error"] = (
            capo_migrationhubstrategy.types.app_unit_error._deserialize_json(
                data["appUnitError"]
            )
        )
    if data.get("resultList") is not None:
        import capo_migrationhubstrategy.types.result_list

        out["result_list"] = (
            capo_migrationhubstrategy.types.result_list._deserialize_json(
                data["resultList"]
            )
        )
    return out
