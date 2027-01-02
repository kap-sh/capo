"""Generated from Smithy shape ``com.amazonaws.servicequotas#StartQuotaUtilizationReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.report_id
    import capo_service_quotas.types.report_message
    import capo_service_quotas.types.report_status


class StartQuotaUtilizationReportResponse(TypedDict, closed=True):
    report_id: NotRequired["capo_service_quotas.types.report_id.ReportId"]
    """<p>A unique identifier for the quota utilization report. Use this identifier with the <code>GetQuotaUtilizationReport</code> operation to retrieve the report results.</p>"""
    status: NotRequired["capo_service_quotas.types.report_status.ReportStatus"]
    """<p>The current status of the report generation. The status will be <code>PENDING</code> when the report is first initiated.</p>"""
    message: NotRequired["capo_service_quotas.types.report_message.ReportMessage"]
    """<p>An optional message providing additional information about the report generation status. This field may contain details about the report initiation or indicate if an existing recent report is being reused.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartQuotaUtilizationReportResponse:
    out: StartQuotaUtilizationReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReportId") is not None:
        out["report_id"] = data["ReportId"]
    if data.get("Status") is not None:
        import capo_service_quotas.types.report_status

        out["status"] = (
            capo_service_quotas.types.report_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
