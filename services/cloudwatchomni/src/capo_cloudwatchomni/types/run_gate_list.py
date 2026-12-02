"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RunGateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.run_gate

RunGateList: TypeAlias = list["capo_cloudwatchomni.types.run_gate.RunGate"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RunGateList) -> list:
    import capo_cloudwatchomni.types.run_gate

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.run_gate.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> RunGateList:
    import capo_cloudwatchomni.types.run_gate

    out: RunGateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.run_gate.deserialize_cbor(item))
    return out
