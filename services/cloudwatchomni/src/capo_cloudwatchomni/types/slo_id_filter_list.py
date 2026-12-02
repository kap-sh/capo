"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloIdFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_id

SloIdFilterList: TypeAlias = list["capo_cloudwatchomni.types.slo_id.SloId"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloIdFilterList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> SloIdFilterList:
    return [item for item in data if item is not None]
