"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AnomalyList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.anomaly

AnomalyList: TypeAlias = list["capo_cloudwatchomni.types.anomaly.Anomaly"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AnomalyList:
    import capo_cloudwatchomni.types.anomaly

    out: AnomalyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.anomaly._deserialize_cbor(item))
    return out


def _redact_sensitive(value: AnomalyList) -> list[Any]:
    import capo_cloudwatchomni.types.anomaly

    return [capo_cloudwatchomni.types.anomaly._redact_sensitive(item) for item in value]
