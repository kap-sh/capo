"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AlertNameFilterList``."""

from typing import TypeAlias

AlertNameFilterList: TypeAlias = list["str"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AlertNameFilterList) -> list:
    return list(value)
