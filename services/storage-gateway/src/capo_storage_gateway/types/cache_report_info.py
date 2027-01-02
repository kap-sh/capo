"""Generated from Smithy shape ``com.amazonaws.storagegateway#CacheReportInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.cache_report_arn
    import capo_storage_gateway.types.cache_report_filter_list
    import capo_storage_gateway.types.cache_report_name
    import capo_storage_gateway.types.cache_report_status
    import capo_storage_gateway.types.file_share_arn
    import capo_storage_gateway.types.location_arn
    import capo_storage_gateway.types.report_completion_percent
    import capo_storage_gateway.types.role
    import capo_storage_gateway.types.tags
    import capo_storage_gateway.types.time


class CacheReportInfo(TypedDict, closed=True):
    cache_report_arn: NotRequired[
        "capo_storage_gateway.types.cache_report_arn.CacheReportARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the cache report you want to describe.</p>"""
    cache_report_status: NotRequired[
        "capo_storage_gateway.types.cache_report_status.CacheReportStatus"
    ]
    """<p>The status of the specified cache report.</p>"""
    report_completion_percent: NotRequired[
        "capo_storage_gateway.types.report_completion_percent.ReportCompletionPercent"
    ]
    """<p>The percentage of the report generation process that has been completed at time of inquiry.</p>"""
    end_time: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The time at which the gateway stopped generating the cache report.</p>"""
    role: NotRequired["capo_storage_gateway.types.role.Role"]
    file_share_arn: NotRequired[
        "capo_storage_gateway.types.file_share_arn.FileShareARN"
    ]
    location_arn: NotRequired["capo_storage_gateway.types.location_arn.LocationARN"]
    """<p>The ARN of the Amazon S3 bucket location where the cache report is saved.</p>"""
    start_time: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The time at which the gateway started generating the cache report.</p>"""
    inclusion_filters: NotRequired[
        "capo_storage_gateway.types.cache_report_filter_list.CacheReportFilterList"
    ]
    """<p>The list of filters and parameters that determine which files are included in the report.</p>"""
    exclusion_filters: NotRequired[
        "capo_storage_gateway.types.cache_report_filter_list.CacheReportFilterList"
    ]
    """<p>The list of filters and parameters that determine which files are excluded from the report.</p>"""
    report_name: NotRequired[
        "capo_storage_gateway.types.cache_report_name.CacheReportName"
    ]
    """<p>The file name of the completed cache report object stored in Amazon S3.</p>"""
    tags: NotRequired["capo_storage_gateway.types.tags.Tags"]
    """<p>The list of key/value tags associated with the report.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CacheReportInfo:
    out: CacheReportInfo = {}  # type: ignore[typeddict-item]
    if data.get("CacheReportARN") is not None:
        out["cache_report_arn"] = data["CacheReportARN"]
    if data.get("CacheReportStatus") is not None:
        import capo_storage_gateway.types.cache_report_status

        out["cache_report_status"] = (
            capo_storage_gateway.types.cache_report_status._deserialize_aws_json_1_1(
                data["CacheReportStatus"]
            )
        )
    if data.get("ReportCompletionPercent") is not None:
        out["report_completion_percent"] = data["ReportCompletionPercent"]
    if data.get("EndTime") is not None:
        import capo_storage_gateway.types.time

        out["end_time"] = capo_storage_gateway.types.time._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("Role") is not None:
        out["role"] = data["Role"]
    if data.get("FileShareARN") is not None:
        out["file_share_arn"] = data["FileShareARN"]
    if data.get("LocationARN") is not None:
        out["location_arn"] = data["LocationARN"]
    if data.get("StartTime") is not None:
        import capo_storage_gateway.types.time

        out["start_time"] = capo_storage_gateway.types.time._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("InclusionFilters") is not None:
        import capo_storage_gateway.types.cache_report_filter_list

        out["inclusion_filters"] = (
            capo_storage_gateway.types.cache_report_filter_list._deserialize_aws_json_1_1(
                data["InclusionFilters"]
            )
        )
    if data.get("ExclusionFilters") is not None:
        import capo_storage_gateway.types.cache_report_filter_list

        out["exclusion_filters"] = (
            capo_storage_gateway.types.cache_report_filter_list._deserialize_aws_json_1_1(
                data["ExclusionFilters"]
            )
        )
    if data.get("ReportName") is not None:
        out["report_name"] = data["ReportName"]
    if data.get("Tags") is not None:
        import capo_storage_gateway.types.tags

        out["tags"] = capo_storage_gateway.types.tags._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
