"""Generated from Smithy shape ``com.amazonaws.context#LongListPropertyValue``."""

from typing import TypeAlias

LongListPropertyValue: TypeAlias = list["int"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LongListPropertyValue) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> LongListPropertyValue:
    return [item for item in data if item is not None]
