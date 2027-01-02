"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#AlertIdFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.alert_id

AlertIdFilterList: TypeAlias = list["capo_cloudwatchomni.types.alert_id.AlertId"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AlertIdFilterList) -> list:
    return list(value)
