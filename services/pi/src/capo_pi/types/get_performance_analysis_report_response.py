"""Generated from Smithy shape ``com.amazonaws.pi#GetPerformanceAnalysisReportResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pi.types.analysis_report


class GetPerformanceAnalysisReportResponse(TypedDict, closed=True):
    analysis_report: NotRequired["capo_pi.types.analysis_report.AnalysisReport"]
    """<p>The summary of the performance analysis report created for a time period.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPerformanceAnalysisReportResponse:
    out: GetPerformanceAnalysisReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("AnalysisReport") is not None:
        import capo_pi.types.analysis_report

        out["analysis_report"] = (
            capo_pi.types.analysis_report._deserialize_aws_json_1_1(
                data["AnalysisReport"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetPerformanceAnalysisReportResponse:
    out: GetPerformanceAnalysisReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("AnalysisReport") is not None:
        import capo_pi.types.analysis_report

        out["analysis_report"] = capo_pi.types.analysis_report._deserialize_cbor(
            data["AnalysisReport"]
        )
    return out


def _redact_sensitive(value: GetPerformanceAnalysisReportResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "analysis_report" in value:
        import capo_pi.types.analysis_report

        out["analysis_report"] = capo_pi.types.analysis_report._redact_sensitive(
            value["analysis_report"]
        )
    return out
