"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ObservationAnomalyList``."""

from typing import TypeAlias

ObservationAnomalyList: TypeAlias = list["str"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ObservationAnomalyList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> ObservationAnomalyList:
    return [item for item in data if item is not None]
