"""Generated from Smithy shape ``com.amazonaws.context#FloatListPropertyValue``."""

from typing import TypeAlias

FloatListPropertyValue: TypeAlias = list["float"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FloatListPropertyValue) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> FloatListPropertyValue:
    return [float(item) for item in data if item is not None]
