"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SourceAccountIdList``."""

from typing import TypeAlias

SourceAccountIdList: TypeAlias = list["str"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SourceAccountIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> SourceAccountIdList:
    return [item for item in data if item is not None]
