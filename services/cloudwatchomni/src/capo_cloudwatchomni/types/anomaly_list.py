"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AnomalyList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.anomaly

AnomalyList: TypeAlias = list["capo_cloudwatchomni.types.anomaly.Anomaly"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AnomalyList) -> list:
    import capo_cloudwatchomni.types.anomaly

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.anomaly.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AnomalyList:
    import capo_cloudwatchomni.types.anomaly

    out: AnomalyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.anomaly.deserialize_cbor(item))
    return out


def redact_sensitive(value: AnomalyList) -> list[Any]:
    import capo_cloudwatchomni.types.anomaly

    return [capo_cloudwatchomni.types.anomaly.redact_sensitive(item) for item in value]
