"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_state

SloStateList: TypeAlias = list["capo_cloudwatchomni.types.slo_state.SloState"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloStateList) -> list:
    import capo_cloudwatchomni.types.slo_state

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.slo_state._serialize_cbor(item))
    return out
