"""Generated from Smithy shape ``com.amazonaws.context#DoubleListPropertyValue``."""

from typing import TypeAlias

DoubleListPropertyValue: TypeAlias = list["float"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DoubleListPropertyValue) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> DoubleListPropertyValue:
    return [float(item) for item in data if item is not None]
