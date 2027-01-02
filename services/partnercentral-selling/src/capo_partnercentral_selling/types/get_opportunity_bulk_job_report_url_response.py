"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#GetOpportunityBulkJobReportUrlResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_file_format
    import capo_partnercentral_selling.types.bulk_report_status
    import capo_partnercentral_selling.types.bulk_report_type
    import capo_partnercentral_selling.types.bulk_report_url
    import capo_partnercentral_selling.types.date_time


class GetOpportunityBulkJobReportUrlResponse(TypedDict, closed=True):
    report_status: (
        "capo_partnercentral_selling.types.bulk_report_status.BulkReportStatus"
    )
    """<p>The status of the report. The <code>Url</code> is returned only when the status is <code>AVAILABLE</code>.</p>"""
    report_type: "capo_partnercentral_selling.types.bulk_report_type.BulkReportType"
    """<p>The records that the report covers.</p>"""
    report_format: "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat"
    """<p>The format of the report.</p>"""
    url: NotRequired["capo_partnercentral_selling.types.bulk_report_url.BulkReportUrl"]
    """<p>A temporary URL for downloading the report. Present only when <code>ReportStatus</code> is <code>AVAILABLE</code>.</p>"""
    expires_at: NotRequired["capo_partnercentral_selling.types.date_time.DateTime"]
    """<p>The date and time, in UTC, when the URL expires. Present only when <code>ReportStatus</code> is <code>AVAILABLE</code>.</p>"""
    failure_reason: NotRequired["str"]
    """<p>The reason that Partner Central couldn't generate the report. Present only when <code>ReportStatus</code> is <code>FAILED</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetOpportunityBulkJobReportUrlResponse:
    out: GetOpportunityBulkJobReportUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReportStatus") is not None:
        import capo_partnercentral_selling.types.bulk_report_status

        out["report_status"] = (
            capo_partnercentral_selling.types.bulk_report_status._deserialize_aws_json_1_0(
                data["ReportStatus"]
            )
        )
    else:
        import typing

        out["report_status"] = typing.cast(
            "capo_partnercentral_selling.types.bulk_report_status.BulkReportStatus", ""
        )
    if data.get("ReportType") is not None:
        import capo_partnercentral_selling.types.bulk_report_type

        out["report_type"] = (
            capo_partnercentral_selling.types.bulk_report_type._deserialize_aws_json_1_0(
                data["ReportType"]
            )
        )
    else:
        import typing

        out["report_type"] = typing.cast(
            "capo_partnercentral_selling.types.bulk_report_type.BulkReportType", ""
        )
    if data.get("ReportFormat") is not None:
        import capo_partnercentral_selling.types.bulk_file_format

        out["report_format"] = (
            capo_partnercentral_selling.types.bulk_file_format._deserialize_aws_json_1_0(
                data["ReportFormat"]
            )
        )
    else:
        import typing

        out["report_format"] = typing.cast(
            "capo_partnercentral_selling.types.bulk_file_format.BulkFileFormat", ""
        )
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("ExpiresAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["expires_at"] = (
            capo_partnercentral_selling.types.date_time._deserialize_aws_json_1_0(
                data["ExpiresAt"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out


def _redact_sensitive(value: GetOpportunityBulkJobReportUrlResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "url" in value:
        out["url"] = "*** Sensitive Data Redacted ***"
    return out
