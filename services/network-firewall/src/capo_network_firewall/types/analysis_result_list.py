"""Generated from Smithy shape ``com.amazonaws.networkfirewall#AnalysisResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_firewall.types.analysis_result

AnalysisResultList: TypeAlias = list[
    "capo_network_firewall.types.analysis_result.AnalysisResult"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AnalysisResultList:
    import capo_network_firewall.types.analysis_result

    out: AnalysisResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_firewall.types.analysis_result._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AnalysisResultList:
    import capo_network_firewall.types.analysis_result

    out: AnalysisResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_network_firewall.types.analysis_result._deserialize_cbor(item))
    return out
