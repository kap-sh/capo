"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#StringList``."""

from typing import TypeAlias

StringList: TypeAlias = list["str"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StringList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> StringList:
    return [item for item in data if item is not None]
