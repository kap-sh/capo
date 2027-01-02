"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SignalTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.signal_type

SignalTypeList: TypeAlias = list["capo_cloudwatchomni.types.signal_type.SignalType"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SignalTypeList) -> list:
    import capo_cloudwatchomni.types.signal_type

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.signal_type._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> SignalTypeList:
    import capo_cloudwatchomni.types.signal_type

    out: SignalTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.signal_type._deserialize_cbor(item))
    return out
