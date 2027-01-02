"""Generated from Smithy shape ``com.amazonaws.pi#AnalysisReportSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.analysis_report_summary

AnalysisReportSummaryList: TypeAlias = list[
    "capo_pi.types.analysis_report_summary.AnalysisReportSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AnalysisReportSummaryList:
    import capo_pi.types.analysis_report_summary

    out: AnalysisReportSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pi.types.analysis_report_summary._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AnalysisReportSummaryList:
    import capo_pi.types.analysis_report_summary

    out: AnalysisReportSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.analysis_report_summary._deserialize_cbor(item))
    return out
