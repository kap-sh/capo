"""Generated from Smithy shape ``com.amazonaws.networkfirewall#AnalysisReportResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.analysis_type_report_result

AnalysisReportResults: TypeAlias = list[
    "capo_network_firewall.types.analysis_type_report_result.AnalysisTypeReportResult"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AnalysisReportResults:
    import capo_network_firewall.types.analysis_type_report_result

    out: AnalysisReportResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.analysis_type_report_result._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AnalysisReportResults:
    import capo_network_firewall.types.analysis_type_report_result

    out: AnalysisReportResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.analysis_type_report_result._deserialize_cbor(
                item
            )
        )
    return out
