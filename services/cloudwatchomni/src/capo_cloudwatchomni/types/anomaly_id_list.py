"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AnomalyIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.anomaly_id

AnomalyIdList: TypeAlias = list["capo_cloudwatchomni.types.anomaly_id.AnomalyId"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AnomalyIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AnomalyIdList:
    return [item for item in data if item is not None]
