"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloNameFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_name

SloNameFilterList: TypeAlias = list["capo_cloudwatchomni.types.slo_name.SloName"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloNameFilterList) -> list:
    return list(value)
