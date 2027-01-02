"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SourceAccountIdList``."""

from typing import TypeAlias

SourceAccountIdList: TypeAlias = list["str"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SourceAccountIdList) -> list:
    return list(value)
