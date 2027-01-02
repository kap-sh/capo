"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloReportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_report

SloReportList: TypeAlias = list["capo_cloudwatchomni.types.slo_report.SloReport"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SloReportList:
    import capo_cloudwatchomni.types.slo_report

    out: SloReportList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.slo_report._deserialize_cbor(item))
    return out
