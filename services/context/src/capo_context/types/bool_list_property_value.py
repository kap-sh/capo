"""Generated from Smithy shape ``com.amazonaws.context#BoolListPropertyValue``."""

from typing import TypeAlias

BoolListPropertyValue: TypeAlias = list["bool"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BoolListPropertyValue) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> BoolListPropertyValue:
    return [item for item in data if item is not None]
