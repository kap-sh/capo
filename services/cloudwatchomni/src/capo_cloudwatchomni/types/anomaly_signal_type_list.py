"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AnomalySignalTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.anomaly_signal_type

AnomalySignalTypeList: TypeAlias = list[
    "capo_cloudwatchomni.types.anomaly_signal_type.AnomalySignalType"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AnomalySignalTypeList) -> list:
    import capo_cloudwatchomni.types.anomaly_signal_type

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.anomaly_signal_type._serialize_cbor(item))
    return out
