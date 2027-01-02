"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloReportIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_id

SloReportIdList: TypeAlias = list["capo_cloudwatchomni.types.slo_id.SloId"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloReportIdList) -> list:
    return list(value)
