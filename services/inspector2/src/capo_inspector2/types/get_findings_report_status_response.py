"""Generated from Smithy shape ``com.amazonaws.inspector2#GetFindingsReportStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.destination
    import capo_inspector2.types.error_message
    import capo_inspector2.types.external_report_status
    import capo_inspector2.types.filter_criteria
    import capo_inspector2.types.report_id
    import capo_inspector2.types.reporting_error_code


class GetFindingsReportStatusResponse(TypedDict, closed=True):
    report_id: NotRequired["capo_inspector2.types.report_id.ReportId"]
    """<p>The ID of the report.</p>"""
    status: NotRequired[
        "capo_inspector2.types.external_report_status.ExternalReportStatus"
    ]
    """<p>The status of the report.</p>"""
    error_code: NotRequired[
        "capo_inspector2.types.reporting_error_code.ReportingErrorCode"
    ]
    """<p>The error code of the report.</p>"""
    error_message: NotRequired["capo_inspector2.types.error_message.ErrorMessage"]
    """<p>The error message of the report.</p>"""
    destination: NotRequired["capo_inspector2.types.destination.Destination"]
    """<p>The destination of the report.</p>"""
    filter_criteria: NotRequired["capo_inspector2.types.filter_criteria.FilterCriteria"]
    """<p>The filter criteria associated with the report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFindingsReportStatusResponse:
    out: GetFindingsReportStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("reportId") is not None:
        out["report_id"] = data["reportId"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("destination") is not None:
        import capo_inspector2.types.destination

        out["destination"] = capo_inspector2.types.destination._deserialize_json(
            data["destination"]
        )
    if data.get("filterCriteria") is not None:
        import capo_inspector2.types.filter_criteria

        out["filter_criteria"] = (
            capo_inspector2.types.filter_criteria._deserialize_json(
                data["filterCriteria"]
            )
        )
    return out
