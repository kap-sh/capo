"""Generated from Smithy shape ``com.amazonaws.networkfirewall#AnalysisReports``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.analysis_report

AnalysisReports: TypeAlias = list[
    "capo_network_firewall.types.analysis_report.AnalysisReport"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AnalysisReports:
    import capo_network_firewall.types.analysis_report

    out: AnalysisReports = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.analysis_report._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AnalysisReports:
    import capo_network_firewall.types.analysis_report

    out: AnalysisReports = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.analysis_report._deserialize_cbor(item))
    return out
