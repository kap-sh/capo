"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloNameFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_name

SloNameFilterList: TypeAlias = list["capo_cloudwatchomni.types.slo_name.SloName"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloNameFilterList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> SloNameFilterList:
    return [item for item in data if item is not None]
