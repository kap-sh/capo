"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#KeyFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.key_filter

KeyFilterList: TypeAlias = list["capo_cloudwatchomni.types.key_filter.KeyFilter"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: KeyFilterList) -> list:
    import capo_cloudwatchomni.types.key_filter

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.key_filter._serialize_cbor(item))
    return out
