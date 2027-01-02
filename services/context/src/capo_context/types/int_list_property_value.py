"""Generated from Smithy shape ``com.amazonaws.context#IntListPropertyValue``."""

from typing import TypeAlias

IntListPropertyValue: TypeAlias = list["int"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntListPropertyValue) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> IntListPropertyValue:
    return [item for item in data if item is not None]
