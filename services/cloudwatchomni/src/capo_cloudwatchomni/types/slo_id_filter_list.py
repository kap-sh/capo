"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloIdFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_id

SloIdFilterList: TypeAlias = list["capo_cloudwatchomni.types.slo_id.SloId"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloIdFilterList) -> list:
    return list(value)
