"""Generated from Smithy shape ``com.amazonaws.context#FloatListPropertyValue``."""

from typing import TypeAlias

FloatListPropertyValue: TypeAlias = list["float"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: FloatListPropertyValue) -> list:
    return list(value)


def deserialize_cbor(data: list) -> FloatListPropertyValue:
    return [float(item) for item in data if item is not None]
