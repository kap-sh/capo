"""Generated from Smithy shape ``com.amazonaws.servicequotas#GetQuotaUtilizationReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.date_time
    import capo_service_quotas.types.next_token
    import capo_service_quotas.types.quota_utilization_info_list
    import capo_service_quotas.types.report_error_code
    import capo_service_quotas.types.report_error_message
    import capo_service_quotas.types.report_id
    import capo_service_quotas.types.report_status
    import capo_service_quotas.types.total_count


class GetQuotaUtilizationReportResponse(TypedDict, closed=True):
    report_id: NotRequired["capo_service_quotas.types.report_id.ReportId"]
    """<p>The unique identifier for the quota utilization report.</p>"""
    status: NotRequired["capo_service_quotas.types.report_status.ReportStatus"]
    """<p>The current status of the report generation. Possible values are:</p> <ul> <li> <p> <code>PENDING</code> - The report generation is in progress. Retry this operation after a few seconds.</p> </li> <li> <p> <code>IN_PROGRESS</code> - The report is being processed. Continue polling until the status changes to <code>COMPLETED</code>.</p> </li> <li> <p> <code>COMPLETED</code> - The report is ready and quota utilization data is available in the response.</p> </li> <li> <p> <code>FAILED</code> - The report generation failed. Check the <code>ErrorCode</code> and <code>ErrorMessage</code> fields for details.</p> </li> </ul>"""
    generated_at: NotRequired["capo_service_quotas.types.date_time.DateTime"]
    """<p>The timestamp when the report was generated, in ISO 8601 format.</p>"""
    total_count: NotRequired["capo_service_quotas.types.total_count.TotalCount"]
    """<p>The total number of quotas included in the report across all pages.</p>"""
    quotas: NotRequired[
        "capo_service_quotas.types.quota_utilization_info_list.QuotaUtilizationInfoList"
    ]
    """<p>A list of quota utilization records, sorted by utilization percentage in descending order. Each record includes the quota code, service code, service name, quota name, namespace, utilization percentage, default value, applied value, and whether the quota is adjustable. Up to 1,000 records are returned per page.</p>"""
    next_token: NotRequired["capo_service_quotas.types.next_token.NextToken"]
    """<p>A token that indicates more results are available. Include this token in the next request to retrieve the next page of results. If this field is not present, you have retrieved all available results.</p>"""
    error_code: NotRequired[
        "capo_service_quotas.types.report_error_code.ReportErrorCode"
    ]
    """<p>An error code indicating the reason for failure when the report status is <code>FAILED</code>. This field is only present when the status is <code>FAILED</code>.</p>"""
    error_message: NotRequired[
        "capo_service_quotas.types.report_error_message.ReportErrorMessage"
    ]
    """<p>A detailed error message describing the failure when the report status is <code>FAILED</code>. This field is only present when the status is <code>FAILED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetQuotaUtilizationReportResponse:
    out: GetQuotaUtilizationReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReportId") is not None:
        out["report_id"] = data["ReportId"]
    if data.get("Status") is not None:
        import capo_service_quotas.types.report_status

        out["status"] = (
            capo_service_quotas.types.report_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("GeneratedAt") is not None:
        import capo_service_quotas.types.date_time

        out["generated_at"] = (
            capo_service_quotas.types.date_time._deserialize_aws_json_1_1(
                data["GeneratedAt"]
            )
        )
    if data.get("TotalCount") is not None:
        out["total_count"] = data["TotalCount"]
    if data.get("Quotas") is not None:
        import capo_service_quotas.types.quota_utilization_info_list

        out["quotas"] = (
            capo_service_quotas.types.quota_utilization_info_list._deserialize_aws_json_1_1(
                data["Quotas"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
