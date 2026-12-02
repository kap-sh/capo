"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AnomalySignalTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.anomaly_signal_type

AnomalySignalTypeList: TypeAlias = list[
    "capo_cloudwatchomni.types.anomaly_signal_type.AnomalySignalType"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AnomalySignalTypeList) -> list:
    import capo_cloudwatchomni.types.anomaly_signal_type

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.anomaly_signal_type.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AnomalySignalTypeList:
    import capo_cloudwatchomni.types.anomaly_signal_type

    out: AnomalySignalTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.anomaly_signal_type.deserialize_cbor(item))
    return out
